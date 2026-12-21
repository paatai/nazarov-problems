Curated by Paata Ivanisvili

# Hostile audit A — target `fiid-o2` (problem N196, item (5)(d): tricosm and hexacosm groups)

Audited version: `targets/fiid-o2/constructor_A.md`, md5 326487503f4ab8747eb7d9028590460f, 1048 lines (checked at 08:27
and again at 08:58 PT: unchanged); code in `targets/fiid-o2/code_A/` (9 scripts). Auditor's code and outputs:
`targets/fiid-o2/code_audit_A/`. Sheet compared against: `problems/N196-is-the-cayley-graph-of-the-only-cayley-graph-wit/problem.tex`
at commit 7a0d94ee (315 lines, md5 3b3a88c3c0abbe3074d05d1c109c034e), which contains item (7) and the rewritten
"Still open" paragraph. Line numbers "c.NNN" refer to `constructor_A.md`, "sheet NNN" to that `problem.tex`.

## Verdict in brief

**Overall: VALID WITH FIXES (F1–F4).** Every proof checks. I found no gap that needs a new lemma. The fixes are:

- **F1 (scope of one claim).** Corollaries B4, B5 and Z claim Borel-matchability for *every* generating set. Their
  proofs send the sets that fail (ii)–(iv) of Lemma 6.1 to "Theorem B, B″ or Corollary C′". Corollary C′ (sheet
  (5)(c)) gives an FIID perfect matching only. So Borel-matchability is not proved when ⟨S_odd⟩ has finite index and
  no Borel result applies, for example S = {t^{±1}, (e₁t)^{±1}} in either group. What *is* proved, by exactly the
  constructor's arguments: in both groups every Cay(Γ,S) has an FIID perfect matching, and S is Borel-matchable whenever
  ⟨S_odd⟩ has infinite index. That covers every set in the class of (5)(d), so target (b) and the FIID answer are
  unaffected.
- **F2 (credit for the O2 examples, c.655–659).** The two three-element sets of constructor D's lemma O2 were already
  covered through subsets by existing sheet items: the hexacosm one is Borel by (5)(b), the tricosm one is FIID by
  (4)(b). The two (5)(d) examples need no such caveat.
- **F3 (citation).** Gallai's lemma should be cited as Lovász–Plummer, Theorem 3.1.13, or through Exercise 3.2.5 or
  Theorem 5.5.24.
- **F4 (sheet text).** The proposed items (N), (N+1) were written against the sheet before item (7). They need new
  numbering, the F1 restriction, one inaccurate sentence on t-exponent ±4, and consequential edits to (4)(a), (5)(d),
  (7)(c), the header, the Answer box, the credit and "Still open". The full replacement text is in §9.

Per-result verdicts are in §8. Novelty: Theorems H, K, K″, K⁺, B‴, O and Corollaries H1–H3, K1, K4, K5, B4, B5, O1, Z
(as corrected) are NEW AS FAR AS WE CAN TELL. The FIID statement of Corollary Z for the sets with ⟨S_odd⟩ of finite
index is KNOWN: it is BKS Theorem 1.4 through sheet (5)(c).

## §0 Reading record (PT times from `TZ=America/Los_Angeles date`)

- 08:26 `targets/ROLES.md` (all).
- 08:26 `targets/fiid-o2/AUDIT.md` (all; coordinator summary of constructor A). Re-read 09:07.
- 08:26 `problems/N196-*/problem.tex` (all; 263 lines in the checkout as first opened).
- 08:27–08:34 `targets/fiid-o2/constructor_A.md`, all 1048 lines (md5 checked: 326487503f4ab8747eb7d9028590460f), with
  a first hand check of §§2–4 and §§6–11. Second full pass of c.1–1048 at 09:01–09:05 while writing §§2–6 below.
- 08:35–08:41 `targets/fiid-matchings/constructor_D.md` (version 2, md5 ce9c4ec8919a5af7b5c3b4a60aa8a4db), all 895 lines:
  §3 (setting, §3.2 FIID reduction, §3.3 import I1), §4 (Lemma T, Lemma T* and proofs), §5, §6.1–6.5 (Theorems B, B″,
  Corollaries C, C′, Lemma 6.1, Lemma 6.2, Proposition 6.3, Lemma 6.4, Theorems D, D′, D″, Corollary D‴, Lemma F0,
  Corollary F, missing lemma O2), §7–§9. Statements of Theorems A, B, B″, Corollary C′ and Lemma 6.1 re-read at 09:06.
- 08:41 `targets/fiid-matchings/blind_reconstruction_D.md` (all 410 lines; §2 Lemma G and the splicing remark are the
  source of constructor A's Lemma G and Lemma Sp).
- 08:44 `targets/fiid-matchings/audit_hostile_D.md` (all 447 lines).
- 08:45 `targets/fiid-matchings/blind_statements_D.md` (all 71 lines).
- 08:46 `targets/fiid-matchings/AUDIT.md`: sections "Constructor C", "Blind reconstruction C", "Verdict on constructor C"
  (lines 96–200), "Constructor D" (202–232), "Hostile audit D" (269–317), "Blind reconstruction D" (363–387),
  "Coordinator verdict on constructor D" (389–400). The constructor E sections were not opened.
- 08:39–08:44 reruns of all 9 scripts of `code_A/` (`nice -n 10`, at most two processes at a time), with their negative
  controls; logs in `/tmp/hostA_o2/`. The reruns created a byte-code cache directory `code_A/__pycache__/` (ignored by
  git). I deleted it right after the reruns, and later runs used `PYTHONDONTWRITEBYTECODE=1`. Nothing else outside the
  two permitted paths was written in the repository.
- 08:44–08:52 auditor's scripts written and run: `code_audit_A/gamma.py`, `case_split.py` (output
  `case_split_out.txt`, 08:46), `switch_O.py` (started 08:52–08:53, with the controls), `subset_check.py` (08:52; output
  `subset_check_out.txt`, rerun 09:08).
- 08:48 coordinator note: the hostile audit of `fiid-mapping-tori` (remark R8 there; I did not open that file) found
  that both O2 examples of constructor D are covered by existing sheet items through subsets; the sheet now has item
  (7) and a rewritten "Still open". I was asked to check (i) the Part (a) credit and (ii) the Part (b) claim against the
  current sheet. Answered in §5.3 and F2, F4.
- 08:50 current sheet re-read in full (commit 7a0d94ee, 315 lines, md5 3b3a88c3c0abbe3074d05d1c109c034e): items (4)(a),
  (5), (7), proof in brief of (5) and (7), credit, "Still open", audit record line, bibliography.
- 08:53 literature downloaded to `/tmp/hostA_o2/lit/` (not to the repository): BKS = arXiv:2106.01988v2 (Theorem 1.4,
  Question 1.5, Lemma 9.1, Proposition 9.7); Weilacher = arXiv:2104.14646v2 (Theorem 1, Theorem 2, Problem 4 and its
  footnote); CJMST = arXiv:2009.06721v3 (Theorem 1.3, Theorem 4.8(a), Definition 3.2, Theorem 6.4).
- 08:54 Lovász–Plummer, *Matching Theory* (text copy): Theorem 3.1.13 (Gallai's Lemma), Exercise 3.2.5, Theorem 5.5.24.
- 08:55–08:57 citation searches: OpenAlex (work ids; budget exhausted after two queries, "resets at 20:16 UTC"), a second
  public citation index (works citing CJMST: 70; for BKS and Weilacher it returned "Too Many Requests" three times),
  arXiv API keyword searches (12 queries) and abstracts of 8 hits. Retried 08:58–09:01: still rate-limited.
- 09:06 `/tmp/hostA_o2/lit/*.txt` re-checked for the exact wording quoted in §1 and §5.
- 09:01–09:14 this file written (§§0–9), §9 last. `switch_O.py break1` finished at 09:09 and the main run at 09:10;
  `break2` ran from 09:09 to 09:29.
- 09:15 `code_audit_A/switch_O_sigma.py` written and run, after `break2` showed no errors for q = 7 and q = 9. It lists
  the cases each control changes; R4 corrected accordingly.
- 09:26–09:27 outputs copied to `code_audit_A/`. Three British spellings in my code (a function name and two comments)
  changed to American; `subset_check.py` and `switch_O_sigma.py` rerun with identical output.
- 09:27–09:29 every sheet passage quoted in §9 re-checked against `problem.tex` (md5 unchanged); line references in
  §5.3 and §9 corrected.
- 09:29–09:31 `break2` output copied, §4.2 completed, final checks (company names, spelling, first person in §9).

Not opened (as instructed): `targets/fiid-o2/blind_statements_A.md`, `targets/fiid-o2/blind_reconstruction_A.md`
(present in the checkout since about 08:58) and any `code_blind_A/` in `targets/fiid-o2/`; `targets/fiid-mapping-tori/`;
constructor E of fiid-matchings and its audits; `STATE.md`; `PROGRESS.md`; `/tmp/audA_rm` (another session's files).

## §1 Cited results, with their hypotheses

From constructor_D (verified with hostile audit D and blind reconstruction D; I re-read each statement and checked
that every use below meets its hypotheses):

- **§3.2 (FIID reduction).** A Borel perfect matching of the Schreier graph of the free part of the Bernoulli shift
  gives an FIID perfect matching of Cay(Γ,S). Used in every result; it needs nothing beyond a free Borel action.
- **I1 (§3.3).** For every N and every free Borel action of Γ there is a Borel partition X = A ⊔ B with all components of
  𝒢^{≤N}[A] and 𝒢^{≤N}[B] finite. This is CJMST Theorem 1.3 (= Theorem 6.4; hypothesis: a normal series with
  torsion-free abelian quotients of finite Q-rank, top quotient of polynomial growth, here 1 ⊲ Z² ⊲ Γ) together with
  Theorem 4.8(a) (finite Borel asymptotic dimension gives asi ≤ 1, Definition 3.2). Checked in the downloaded text.
- **Lemma T\* (§4.5).** Hypotheses (H1\*): a column generator of infinite order in S; columns are the left cosets of its
  cyclic group; Φ is a finite left-invariant family of perfect matchings made of its edges. (H2\*): for every ordered
  pair (P,Q), a transition system (pairs of active columns, base points, at most k₀ passive bridges per pair, no
  column a bridge of two pairs) with (a) pointwise distances ≤ D and (b) a gadget for both orientations in every
  window of ℓ consecutive positions. Conclusion: Borel perfect matchings for every free Borel action. The proof works
  with cosets g⟨a⟩ and positions ga^j only (constructor list item 5; I checked §4.5 of constructor_D: no step uses
  that the columns are vertical lines or that t ∈ S).
- **Theorem B.** S contains an odd element and a translation ⟹ conclusions of Theorem A (Borel for every free Borel
  action, hence FIID).
- **Theorem B″.** S contains a with h(a) = ±1 and an even b ∉ ⟨a⟩ ⟹ conclusions of Theorem A.
- **Corollary C′.** If H = ⟨S_odd⟩ has finite index, Cay(Γ,S) has an FIID perfect matching. Its proof ends "No Borel
  version is claimed" (constructor_D c.410–411). This matters for F1.
- **Lemma 6.1.** S is covered by none of B, B″, C′ iff (ii) no translation, (iii) every odd element has |h| ≥ 3, (iv)
  ⟨S_odd⟩ has infinite index; such S contains an element of non-zero even t-exponent. Its proof shows: under (iv),
  B″ fails iff (iii) holds.
- **Lemma F0.** Borel-matchability is invariant under automorphisms of Γ.
- **Corollary F.** (a) Tricosm: S with an element of t-exponent ±2 is Borel-matchable. (b) Hexacosm: the same if S
  contains (w,2) with w ∈ (I+ρ)Z².
- **ψ_u (§6.5).** For every u ∈ Z², the identity on Z² and t ↦ (u,1) defines an automorphism.

Other cited results:

- **Lemma G** (blind_reconstruction_D §2, reproduced c.391–425). Not separately audited before; I checked the reproduced
  proof line by line (§3.1).
- **Gallai's lemma**, Lovász–Plummer, *Matching Theory*, Theorem 3.1.13: "If graph G is connected and ν(G − u) = ν(G)
  for each u ∈ V(G), then G is factor-critical." The constructor's formulation (c.764–766, "every vertex of G is missed
  by some maximum matching", conclusion "G − v has a perfect matching for every v; in particular |V(G)| is odd") is
  equivalent. Exercise 3.2.5 of the same book: "every connected graph with a point transitive automorphism group is
  either factor-critical or has a perfect matching"; Theorem 5.5.24: a connected point-transitive graph with p points
  is factor-critical if p is odd, and elementary bipartite or bicritical if p is even.
- **BKS Theorem 1.4** (v2, lines 116–122): for finitely generated Γ, if Γ ≅ Z ⋉ Δ with Δ finite normal of odd order,
  no bipartite Cayley graph of Γ has an FIID perfect matching; otherwise every bipartite Cayley graph does. Used only
  through Corollary C′.

## §2 Part (a): Theorem H and Corollaries H1–H4

**Lemma 2.1** (c.130–144). (i) The cocycle identity W_{p+q} = W_p + ρ^{2p}W_q is the group law and holds for all
p, q ∈ Z. ρ² has order 3 without eigenvalue 1 in both groups, so I+ρ²+ρ⁴ = 0, W₃ = 0 and c³ = t⁶ is central. (ii) The
decomposition by height parity is correct. (iii) The conjugation formula is correct by direct multiplication, and it is
3-periodic. VALID.

**Lemma 2.2** (c.146–159). This is constructor_D's phase computation; it uses only h(gc) = h(g)+2. I checked the
table (π₀,π₁) = (0,0),(1,0),(1,1),(0,1) and π₀(r) − π₁(r) ≡ r, and evaluated it on points in `code_A/helical_algebra.py`
(H8) (rerun) and in my `switch_O.py` for the analogous t^q phases. VALID.

**Lemma 2.3** (c.161–169), list item 2. For j ∈ 3Z, c^j = t^{2j} is central, so y(j)a = (v,0)a c^j. Then
(v,0)a = (v+w_a, 1+2η₀) = (v+A₀, 1)c^{η₀} because y_{x,1}(η₀) = (x+ρW_{η₀}, 1+2η₀). The factor ρ on type-1 columns
is what puts ρ into A₀ = w_a − ρW_{η₀}. (O) is the same computation with y_{x,0}(η₁) = (x+W_{η₁}, 2η₁). VALID.

**Lemma 2.4** (c.171–187), list items 1 and 6, including negative h(a). For h(a) ≤ −1, η₀ = (h(a)−1)/2 ≤ −1. The
identity W_{η₁} = W₁ + ρ²W_{η₀} is the cocycle identity with p = 1, q = η₀, valid for all integers, and c^{−η₀} =
(−ρ^{−2η₀}W_{η₀}, −2η₀) follows from W₀ = 0. So Δ = (I+ρ)A₀ − w and ac^{−η₀} = (A₀,1) for every odd a.

Independent hand check with a negative exponent: tricosm, c = ((1,1),2), a = ((2,0),−3), η₀ = −2. Here W_{−1} = (1,0)
and W_{−2} = (1,1), so A₀ = (2,0) − ρ(1,1) = (3,0), A₁ = ρ(2,0) − W_{−1} = (−1,2), and Δ = (2,2) = (I+ρ)A₀ − w. These are
the values printed by the rerun of `helical_gadgets.py`.

(ii): det(I+ρ) = 3 and the coordinate-sum computation identify (I+ρ)Z² = {x+y ≡ 0 mod 3}. If Δ were in it, then
w = (I+ρ)A₀ − Δ would be too. The sign symmetry (w,−2)⁻¹ = (−ρ²w, 2) is correct. VALID.

**Theorem H** (c.243–293) against the verified Lemma T\*, list items 3–5. (H1\*): c has infinite order; Φ = {R^{(r)}}
is a left-invariant family of c-edge perfect matchings; columns are the cosets (v,ε)⟨c⟩ with positions (v,ε)c^j.
(H2\*) is needed for all 12 ordered pairs:

- The opposite pairs (R^{(x)}, R^{(x+2)}) fall in case 1 or 2 according to the parity of x, since η₁ = η₀+1.
- The adjacent pairs {m, m+1} fall in case 3 (m even) or case 4 (m odd).

Case-by-case checks:

- Case 1: s ≡ π₀(r_lo) and s+η₀ ≡ π₀(r_lo) + r_lo ≡ π₁(r_lo), since r_lo ≡ η₀. Both are holes on active columns of
  types 0 and 1.
- Case 3: the bridge κ(v+A₀,1) is of type 1, hence passive for {m, m+1} with m even; P and Q have the common parity
  π₁(m) there. The second edge is z(t)a = y_{v+A₀+A₁,0}(t+η₁) = y′(t+η₁) by (O), applied at a position t ∈ 3Z of the
  bridge (t ranges over a residue class mod 6). The two defect orders give t₁ ≡ π and t₂ = t₁ ± (odd), so (min, max)
  is a defect.
- Cases 2 and 4 are symmetric.

v ↦ v+A₀ is a bijection (case 1: pairs cover all columns) and is injective (case 3: no column is a bridge of two
pairs); Z² = V₀ ⊔ (V₀+Δ) holds by the floor construction.

(H2\*a): b⁻¹b′ = (ρ^{−ε}X, ε′−ε) does not depend on v, and conjugation by c^j is 3-periodic, so one finite G_fin
serves all pairs (list item 4). (H2\*b): e = |η₀|+|η₁|+6 and ℓ = 2e+6. The constants D, ℓ, k₀ = 1 are uniform over
pairs and over the 12 ordered pairs, as Lemma T\* requires. VALID.

**Corollaries H1–H4** (c.303–336), list items 6–7. H1: S contains an odd element because χ is onto, and Lemma 2.4(ii)
gives Δ ≠ 0. H2 combines F(a), F(b) and H1. H3: I re-did the generation computation: ac⁻¹ = ((0,−1),1), then e₂, then
t = e₂·b. My `gamma.py` index computation gives index 1. e₁ ∉ (I+ρ)Z², and the data A₀ = (0,−1), A₁ = 0,
Δ = (0,−1) are correct. H4 is Lemma 6.1 plus H2. All VALID.

## §3 Part (b)

### 3.1 Lemma G, Lemma S, Lemma Sp, Proposition C (list item 12)

**Lemma G** (c.391–425), as reproduced; it was not separately audited before.

- φ_x(g) = g⁻¹·x is a graph isomorphism onto the orbit, and Π_{kx} = φ_x(k⁻¹Π₀). Both follow from
  φ_{kx} = φ_x ∘ L_{k⁻¹}.
- Step 1: d(u,u′) ≤ 2R+1 ≤ N.
- Step 2: (a)-partners lie in B(U,1) ⊆ K, and (b)-partners lie at distance ≥ R ≥ 3 from U. So the two rules never
  compete for a point, and each is an involution.
- Step 3, list item 12: a component C of 𝒢[V∖V₁] is connected and lies in B(U,R) ∩ V, hence in one K and one L, and
  x_K, y_L lie in one orbit. Transport of (TL), applied to k⁻¹ and F = φ_{x_K}⁻¹(U∩K), gives M agreeing with Π_{x_K} on
  B(U∩K,1) and with Π_{y_L} outside B(U∩K,R−1).
- Contradiction argument: if M(z) = z″ for a free z and z″ were matched by rule (a), then z″ ∈ B(U,1) is adjacent to
  z ∈ K, so z″ ∈ K and z″ ∈ B(U∩K,1). Then M(z″) is the (a)-partner, not z. Likewise for rule (b) with L, using
  d(z″,U) ≥ R > R−1. So M maps the free points of C to free points of C.
- Borel measurability: all choices are made from finite configurations with Borel base points.

VALID.

**Lemma S** (c.427–462). The windows have length ℓ inside intervals of length ≥ 2D₁+1 = 2ℓ+7, so they are disjoint.
Distinct maximal intervals are separated by a missing integer.

- Holes for (Q,P) at s⁻ ≡ π_κ(Q) and for (P,Q) at s⁺ ≡ π_κ(P) make the P-rungs tile (s⁻,s⁺) and the Q-rungs tile the
  complementary gaps.
- On bridges P = Q, and defects for P are tiled by the other matching.
- Agreement with P on B(F,1): an active column meeting B(F,1) belongs to a pair with H_π ≠ ∅. Holes and defects are
  ≥ D₁−ℓ+1 = 4 positions away from every n ∈ H_π.
- Agreement with Q outside B(F, D+D₁+1): use (H2\*a) across columns and D₁ c-steps along a column.

VALID.

**Lemma Sp** (c.464–474). The two cross cases (z ∈ F_i with M_i(z) ∉ F_i, and z ∉ F_i with M′(z) ∈ F_i) are handled
correctly: both use that M_i = Q_i outside F_i and M′ = Q_i on B(F_i,1). VALID. My `switch_O.py` checks the splice
with the smaller sets F_{i+1} := F_i ∪ {z : M′(z) ≠ Q_{i+1}(z)}; that is all the induction uses.

**Proposition C** (c.476–484). (H2\*) is symmetric in the two orientations, so one system per unordered adjacent pair
suffices. L_kP₀ = P_{h(k)}. A chain of ≤ ⌊q/2⌋ adjacent steps gives (TL) with R = 2+⌊q/2⌋r₁ ≥ 3. VALID.

### 3.2 Lemmas 7.1, 7.2, Proposition 7.3, Theorem K, Corollary K1 (list item 11)

**Lemma 7.1** (c.488–506): ρ^{2m} has order 3 when 3 ∤ m in both groups, since gcd(6,2m) = 2 in the hexacosm. The
statements about parity on columns and about which columns are active for adjacent and opposite phases are correct.
VALID.

**Lemma 7.2** (c.508–526).

- (ii): g = gcd(2m,h_a) is odd, L = 2m/g is even, and Σk(ε_i) = h_a/g is odd.
- (iii): the telescoping product is correct.
- (iv): only the i = 0 term depends on σ₀. Changing σ₀ changes Δ by ρ^{ε₀}(x₁−x₀), which is non-zero iff cac⁻¹ ≠ a.
- Commuting case: C(c) ∩ Z² = 0, h is injective on C(c), and the product a^L c^{−Lh_a/2m} = 1.

VALID.

**Proposition 7.3** (c.528–536). This is a negative statement, not used by Corollary Z. For h(a) ≡ 3 (mod 8) the hole
conditions force x = 0; for ≡ 5 they force x = 3. Columns of type r+1 have no gadget. VALID.

**Theorem K** (c.542–574).

- Parity: s′ − s = Σ_{i<L}k(ε_i) + Σ_{i=1}^{L−1}(t_i−x_i) = (odd) + (L−1 odd terms) ≡ 0.
- Every edge leaves a column at a position ≡ σ_i (mod 3), so the offset A_{ε_i}(σ_i) of Lemma 7.2(i) applies.
- The bridges κ(v+U_i, ε_i) have distinct types ≠ ε₀. A column of type ε_i is the i-th bridge of exactly one pair,
  v = (base) − U_i.
- (H2\*a) and (H2\*b) hold with e = L(K+6).

VALID.

**Corollary K1** (c.584–596). Generation is correct, since b³ = t³ by (F2). For the explicit data, the types along the
cycle are always {0,1,2,3} as integers, so Δ = d₀+d₁+d₂+d₀ = e₁ for every ε₀, as stated. VALID.

### 3.3 Theorem K″, Corollary K4, Theorem K⁺, Corollary K5

**Theorem K″** (c.602–642).

- Case A (h_b ≡ 0 mod 8): a single b-edge at j ∈ 3Z with even shift h_b/4.
- Case C (h_b ≡ 2 mod 4): σ with h_b + 2σh ≡ 0 (mod 8) exists because ±2h covers {2, 6} mod 8. The types ε₀, ε₀+2,
  ε₀+2+σh are distinct, and the parity is (h_b+2σh)/4 + 2 odd ≡ 0.
- Case B (h_b ≡ 4 mod 8): the route g,g,b,g,g passes through the three passive types. The b-edge leaves β² at a
  position t₂ ∈ 3Z, so ρ^{4t₂} = I. A type-ε₂ column is β² of pair u and β³ of pair u−Δ, and the V₀ partition makes
  these exclusive.
- Parity: h + h_b/4 + (four odd) ≡ 0.

VALID.

**Corollary K4** (c.644–653). C(c) is infinite cyclic, its generator g₀ has odd t-exponent dividing 4, and c = g₀⁴.
ψ_{u₀} sends t⁴ to c. S′ = ψ⁻¹(S) has its odd elements in ⟨t⟩ and an even b ∉ ⟨t⟩ with w_b ≠ 0. Lemma F0 transfers
the result back. VALID.

**Theorem K⁺ and Corollary K5** (c.661–692).

- (R1) makes the bridge types distinct and non-zero.
- (R2) is exactly the hole parity.
- (R3): the central case uses (v,ε₀)g₁⋯g_n = (v+ρ^{ε₀}D, ε₀)c^{H_n/2m}.
- K5's 2-adic criterion: h_g/d + 2m/d is odd iff ν₂(h_g) ≠ ν₂(2m).
- The §9 example route gives residues 3,6,9,5,8,1,4,0 (mod 10) and H₈/10 + 7 = 10, which is even.

VALID. Neither result is used by Corollary Z.

### 3.4 Lemma 10.1, Theorem B‴, Corollaries B4, B5 (list item 13)

**Lemma 10.1** (c.707–719). P_π is a perfect matching because a is odd. A hole for (P_π, P_{1−π}) is exactly
χ(y(s)) = π. For j ∈ 3Z, a^j is central, so y(j)b = xba^j = y′(j). Both ends have χ = χ(x)+j because b is even.
ℓ = 6. VALID.

**Theorem B‴** (c.721–773).

- (i): T is a bijection of the columns, since n ↦ n′ is a translation of Z/m. Its cycles have length L | m, so L is
  odd. Changing σ(n₀) changes τ*_C by ρ^{n₀}(u₁−u₀) ≠ 0. The label i + [v ∉ V_C] mod 2 increases by 1 under T,
  including the wrap-around, because L−1 is even.
- (ii) and (iii): these are explicit matchings of Q = Γ/⟨a⟩. In (iii), b̄₁ has order m, b₁^m = a^{h₁} by (F2), and
  μ ≠ 0.
- (iv), list item 13: N = H ∩ Z̄ is normal in H, of finite index in H and in Z̄. 2N is characteristic in N, hence
  normal in H. |F| = 4[H:N] is even. G_F is connected and vertex-transitive (left multiplication). Gallai's lemma, in
  the equivalent form quoted in §1, gives a perfect matching 𝓜_F.
- The lift of 𝓜_F: right multiplication by ē maps q₀(2N) onto q₀ē(2N) because 2N ⊴ H. The rule seen from the other
  end is multiplication by ē⁻¹ ∈ Ē, so the lift is an involution, also when ē² ∈ 2N. Translating by left coset
  representatives of H in Q extends it to Q.

VALID. Gallai's lemma is correctly stated and correctly applied; only the citation is imprecise (F3).

**Corollary B4** (c.775–787). (T1): L = H ∩ Z² has rank 0 or 2, since ρ^{h(a)} has order 3 and no real eigenvector.
L = 0 makes H infinite cyclic, a is non-central, and some even s fails to commute with a, so B‴(i) applies. (T2):
ρ^{h_a} = I, and ρ^{2m} has no eigenvalue 1, so ac ≠ ca and Theorem K applies. The (ii)–(iv) branch is VALID.

The first sentence, "If S does not satisfy (ii)–(iv) of Lemma 6.1, it is covered by Theorem B, B″ or Corollary C′",
does not support the stated conclusion "is Borel-matchable": C′ gives FIID only. Example: tricosm S = {t^{±1}, (e₁t)^{±1}}
has the non-central odd element e₁t. It has no even element, so B, B″ and every Borel result of constructor A fail
(each needs an even element). Only C′ covers it; my `case_split.py` confirms this, see §4. VALID WITH FIX F1.

**Corollary B5** (c.789–795). The central branch: all odd elements lie in ⟨t³⟩, so Γ = ⟨S_even⟩⟨t³⟩ and the index of
⟨a, S_even⟩ is ≤ |h(a)|/3, and B‴(iv) gives Borel. The non-central branch inherits B4's scope. VALID WITH FIX F1.

### 3.5 Lemma O.1, Lemma S⁺, Lemma O.2, Theorem O, Corollary O1 (list items 8, 9, 10)

**Lemma O.1** (c.812–821). Since q is odd, qj ≡ 0 or q (mod 2q) by the parity of j. On an active column, a hole for
(P_r,P_{r+1}) has h ≡ r and a hole for (P_{r+1},P_r) has h ≡ r+q (mod 2q). VALID.

**Lemma S⁺** (c.831–841), list item 9. In Lemma S only three facts about bridges are used: (a) every defect on a
bridge is a defect for P, and P = Q there; (b) gadgets of one pair use disjoint windows; (c) (H2\*a) holds on all
columns of G_π. All three survive when a gadget uses only a sub-list of the bridges. The transport by L_t needs only
that L_t is an automorphism of Cay(Γ,S), which holds for every group element, whether or not t ∈ S, and that
L_tP_r = P_{r+1}. Constants are preserved. VALID.

**Lemma O.2** (c.843–858), list item 10. det(I−ρ^{±1}) = 1 and I−ρ³ = 2I. (iv): if 3 | q, ac = ca gives
(I−ρ^{2m})u = 2w_c, and det(I−ρ^{2m}) = 3 is odd, so u ∈ 2Z². Conjugation by a translation fixes (w,n) for 6 | n.
My `case_split.py` solves (I−ρ^q)U = u exactly and verifies (U,0)⁻¹a(U,0) = t^q by multiplication in every
instance. VALID.

**Theorem O** (c.860–897), list item 8. I re-derived the bookkeeping.

- Forward gadget: before the i-th b-edge, h ≡ 3(i−1) (mod 6). Each hop adds 3qσ ≡ 3 because q is odd, and ρ^{3(i−1)}
  = (−I)^{i−1}, so the translation part after i b-edges is w·[i odd].
- Reverse gadget, started at (0,3q): before the i-th b⁻¹-edge, h ≡ 3i (mod 6). b⁻¹ = (−w,−6k) because ρ⁶ = I, so the
  edge adds −(−1)^i w = (−1)^{i−1}w.
- Bridge types: h(p_{2i−1}) ≡ 6ki and h(p′_{2i−1}) ≡ −6ki ≡ 6k(L−i) (mod q). So the reverse gadget meets τ_i at step
  L−i, with translation w·[(L−i) odd] = w·[i even], since L is odd. The two orientations therefore use complementary
  bridges κ(v,τ_i) and κ(v+w,τ_i).
- End points: 6kL = q·(6k/gcd(q,6k)), and 6k/gcd(q,6k) is even because the gcd is odd. Σσ is a sum of L−1 signs, an
  even number. So h(p_{2L−1}) ≡ 0 and h(p′_{2L−1}) ≡ 3q ≡ q (mod 2q). Both are holes of the right orientation on
  κ(v+w,0).
- Defects: each hop goes from a lower rung end upward, or from an upper end downward by 3 (odd). So (min, max) is
  (lower, upper), a defect.
- G_π ⊆ {κ(v+X,ε) : X ∈ {0,w}}, and the sets {v, v+w}, v ∈ V₀, are disjoint.
- Window: e = L(⌈6k/q⌉+4) bounds L b-edges of ≤ 6k/q+1 positions and L−1 hops of 3. The central t^{6q} gives starts
  in classes 0 and 3 mod 6.
- L = 1 (q | 6k) is consistent: 6k/q = 2(3k/q) is even.

VALID. The negative control "reverse gadget started at (0,q)" is vacuous exactly when 3 | q: then (0,q) and (0,3q)
differ by the central element t^{2q}, which preserves every phase. The constructor notes this (c.967–968), and my
`switch_O.py break1` shows the same pattern (§4).

**Corollary O1** (c.899–918), list item 10.

- Step 1: if some odd element has t-exponent prime to 3, use O.2(ii). Otherwise every element outside E₂ has t-exponent
  in 3Z, so E₂ ≠ ∅, O.2(iv) gives u ∈ 2Z², and then O.2(ii) applies. φ(c) = t^{h(c)} holds for every c ∈ E₂, for
  m of either sign.
- Step 2, case E₂ = ∅: ⟨S⟩ = ⟨S_odd⟩Z₀ with Z₀ ⊆ ⟨t⁶⟩ central and t^{6q} = a⁶ ∈ ⟨S_odd⟩, so the index is ≤ q.
- Step 2, case E₂ ≠ ∅: φ(S) ⊆ ⟨t⟩, because the odd elements commute with t^{2m} and ρ^{2m} has no eigenvalue 1.
- Then Theorem O applies to φ(S), and Lemma F0 transfers the result back.

VALID.

### 3.6 Corollary Z (list item 14) and the exhaustiveness of the case split

Tricosm: Corollary B5. Hexacosm: "if S fails one of (ii)–(iv), it is covered by Theorem B, B″ or Corollary C′;
otherwise Corollary O1". I checked that the case split is exhaustive in both groups, both by hand and numerically
(`case_split.py`, §4). Every generating set either fails (iv) (then (5)(c) applies), or satisfies (iv) and fails (ii)
or (iii) (then B or B″, by Lemma 6.1), or satisfies (ii)–(iv).

For the last class:

- Tricosm: B4 (T1), B4 (T2), or the central branch of B5.
- Hexacosm: O1 (A) or O1 (B).

Hence:

- **Proved (Corollary Z as corrected, "Z′").** In both groups, for every finite symmetric generating set S, Cay(Γ,S)
  has an FIID perfect matching. If ⟨S_odd⟩ has infinite index in Γ, S is Borel-matchable. In particular every set in
  the class of (5)(d) is Borel-matchable.
- **Not proved.** Borel-matchability when ⟨S_odd⟩ has finite index and none of the Borel results applies (B, B″,
  (5)(b), H1, K, K″/K4, K⁺, B‴, O). Example: {t^{±1}, (e₁t)^{±1}}. Note that every Borel result here needs an even
  element.

Verdict on Corollary Z: VALID WITH FIX F1. The FIID statement (the N196 question) and target (b) are fully proved.
Target (b) is the class of (5)(d), which satisfies (iv).

## §4 Numerical evidence (exact integer arithmetic; evidence only)

### 4.1 Reruns of the constructor's scripts (08:39–08:44 PT, `nice -n 10`)

All nine scripts reproduce the totals reported in c.340–375 and c.937–971:

| Script | Normal run | Control |
|---|---|---|
| `helical_algebra.py` | TOTAL bad = 0 | — |
| `helical_gadgets.py` | TOTAL bad = 0 | `break`: 12240 (as reported) |
| `helical_torus.py` | `4 structured`: bad = 0, switches by case {1: 2558, 2: 1262, 3: 1152, 4: 1606}; `6 random`: bad = 0, {1: 878, 2: 448, 3: 690, 4: 584} | `3 random break`: 6288 (> 0) |
| `adjacent_gadgets.py` | TOTAL bad = 0 | 52416 (as reported) |
| `k_plus_checks.py` | TOTAL bad = 0; internal ν₂-equal controls bad > 0 (e.g. g = e₁t^{18}: 12) | — |
| `odd_columns.py` | TOTAL bad = 0 | 2662 (as reported) |
| `gallai_example.py` | TOTAL bad = 0; lift on 375 elements of Q | — |
| `hex_general.py` | TOTAL bad = 0 | 4425 (as reported) |
| `hex_odd_columns.py` | TOTAL bad = 0 | 82 (as reported) |

`helical_torus.py` was run with other instance counts than the constructor's, so the switch counts differ; every
instance gives bad = 0. As the constructor's caveat says, a few random instances have one A-component and no switches.

### 4.2 Auditor's scripts (`targets/fiid-o2/code_audit_A/`; written from the text, not from `code_A/`)

- `gamma.py`. Group law, powers, inverses and centrality in both groups, and membership and index of finitely
  generated subgroups. The index is computed by a Euclidean reduction on t-exponents plus a Hermite normal form of the
  translation lattice span{ρ^{dk}τ}. The self-test (associativity, inverses, center, membership against brute force)
  passes.
- `case_split.py`. The case split of Corollary Z, run on every symmetric generating set made of one, two or three
  classes g^{±1} from the 77 classes in the box |x|,|y| ≤ 1, |n| ≤ 7, plus 4000 random and 4000 targeted sets per
  group. Each set is classified by Lemma 6.1 and the hypotheses of B, B″, C′ are tested. Sets in the class (ii)–(iv)
  are routed through B4 (T1)/(T2)/B5 or O1 (A)/(B), and each route's hypotheses are checked:
  - T1: ⟨S_odd⟩ cyclic, all odd elements commute with a, and an even non-commuting element exists.
  - T2: an even c with 3 ∤ h(c)/2 and ac ≠ ca.
  - B5: index of ⟨a, S_even⟩ ≤ |h(a)|/3, computed exactly.
  - O1 Step 1: the exact U, with (U,0)⁻¹a(U,0) = t^q verified, and φ(c) = t^{h(c)} on E₂.
  - O1 Step 2: φ(b) = b non-central, with h(b) ∈ 6Z∖{0}, t^{±q} ∈ φ(S), and φ(S) generating.

  Output `case_split_out.txt`:

  - Tricosm: 58843 generating sets. B or B″: 21290. C′ together with some Borel result: 11287. **C′ only (FIID only):
    10044.** Class (ii)–(iv): B4-T1 10461, B4-T2 5518, B5 243, all routes valid.
  - Hexacosm: 55979 generating sets. B or B″: 20794. C′ with a Borel result: 10971. **C′ only: 9538.** Class
    (ii)–(iv): O1-A 13426, O1-B 1250, all valid.
  - S = {t^{±1}, (e₁t)^{±1}} generates both groups and is covered by C′ only; no Borel result applies. This is F1.
  - Negative control: non-generating sets satisfying (ii)–(iv). The router must fail on some, and fails on 939 of
    1044 (tricosm) and 878 of 1262 (hexacosm).
  - TOTAL bad = 0.
- `switch_O.py`. An independent implementation of Theorem O, Lemma S⁺ and Lemma Sp, and of (TL) of Proposition C.
  - Gadgets are built by group multiplication from the phases and hop rule of the text.
  - The windows are as in Lemma S (D₁ = ℓ+3, merged intervals, a (Q,P)-gadget in I⁻ and a (P,Q)-gadget in I⁺, with
    ℓ = 2e+6 from the text).
  - For random finite F and every r ∈ Z/2q, both one-step switches P_r → P_{r±1} are obtained by L_{t^r}-transport of
    the base system. Each is checked to be a perfect matching of Cay(Γ,S), by a fixed-point-free involution along
    S-edges, on the region where it differs from the target phase and on its partners, and to agree with the start
    phase on B(F,1).
  - (TL): L_kP₀ = P_{h(k)} on random points, and the spliced chain P₀ → … → P_{h(k) mod 2q} is a perfect matching that
    equals P₀ on B(F,1).
  - Cases (q, w, k, extra generators): (1,(1,0),1), (5,(1,0),1), (5,(1,1),1), (7,(1,0),1), (5,(2,−1),2) (not generating;
    the construction does not need generation), (7,(0,1),1), (3,(1,0),1,+(1,0)t), (9,(1,−1),1,+(0,1)t²), (11,(1,0),1),
    (15,(1,2),1,+(1,0)t²), (5,(1,0),5,+(0,1)t⁶). L ranges over 1, 3, 5, 7, 11.
  - Error types counted: a window without a gadget, a gadget edge not in S, a hole off the pair, a defect off a
    bridge, L_kP₀ ≠ P_{h(k)}, a switch or spliced chain that is not a perfect matching, and disagreement with the start
    phase (or with P₀) on B(F,1).
  - Results, normal mode (`switch_O_out.txt`): 1332 one-step switches (24 to 180 per case) and 73 (TL) instances
    (chains with 200 steps in total), with no error of any type. TOTAL bad = 0.
  - Negative control `break1`, reverse gadget started at height q (`switch_O_break1_out.txt`): errors in each of the
    8 cases with 3 ∤ q (855 to 58632 per case), none for q = 3, 9, 15 (3 | q, see §3.5). TOTAL bad = 231587.
  - Negative control `break2`, every hop a^{+3} (`switch_O_break2_out.txt`): errors in each case that it changes
    according to `switch_O_sigma.py` (`switch_O_sigma_out.txt`): q = 5 (43392, 45984 and 38400), q = 11 (46240) and
    q = 15 (128256). None in the 6 cases it does not change (q = 1, 3, 7, 7, 9 and k = 5; see R4). TOTAL bad = 302272.
- `subset_check.py`. For a set S in Z^n ⋊ Z, every symmetric subset T is checked: K = ⟨T⟩, h(K) = dZ, M = K ∩ Z^n,
  and σ = ρ^d on M. When rank M = 2, the characteristic polynomial is Φ₃ or Φ₆, and an explicit isomorphism with the
  tricosm or hexacosm group is checked on products. T is then routed through `case_split.py`. Output
  `subset_check_out.txt` (TOTAL bad = 0):
  - (5)(d) tricosm {(e₁t³)^{±1}, (t⁴)^{±1}} and hexacosm {(e₁t³)^{±1}, (e₁t²)^{±1}}: the proper symmetric subsets
    generate cyclic groups. The whole sets route through K (tricosm, also K4) and K (hexacosm, also H2).
  - Constructor D's tricosm O2 set {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}}: T = {(t⁴)^{±1}, (e₁t⁴)^{±1}} generates a
    tricosm group in which both elements of T are odd (relative t-exponent ±1). So T is covered by C′, that is, FIID,
    with no Borel result for T. The whole set routes through K4 and B‴(iv), which give Borel.
  - Hexacosm O2 set {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}}: T = {(t⁴)^{±1}, (e₁t²)^{±1}} generates a tricosm group,
    covered by B″, by the t-exponent-±2 clause (relative exponent 2), and by K and B‴(i). So the set was Borel before
    constructor A. T = {(t³)^{±1}, (e₁t²)^{±1}} generates a hexacosm subgroup covered by H2 and K.
  - Φ₃⊕Φ₆ set of sheet (7)(c), {(t⁵)^{±1}, (e₃t⁶)^{±1}, (e₁t⁸)^{±1}}: it generates Γ₄ (index 1).
    - {t⁵, e₃t⁶} generates a hexacosm group, routed through O1 (B), Theorem O.
    - {t⁵, e₁t⁸} generates a tricosm group (relative exponents 5, 8), routed through B4 (T1), B‴(i).
    - {e₃t⁶, e₁t⁸} generates a tricosm group (relative exponents 3, 4), routed through B4 (T2), Theorem K, and K4.
    - Each of these subsets is in the class of (5)(d) for its subgroup; all three routes are Borel.

Resources: at most two processes at a time, `nice -n 10`, every output file under 1 MB.

## §5 Literature, novelty and credit

### 5.1 Searches (December 21, 2026)

- arXiv API, 12 queries: tricosm; hexacosm; "perfect matching" ∧ Borel ∧ Cayley; "factor of iid" ∧ "perfect matching";
  "perfect matchings" ∧ "flat manifold"; "Borel perfect matching"; "asymptotic separation index" ∧ matching; Lyons ∧
  Nazarov ∧ matching; "perfect matching" ∧ one-ended ∧ amenable; "perfect matching" ∧ "Schreier graph" ∧ Borel;
  crystallographic ∧ "perfect matching"; "factor of i.i.d." ∧ "perfect matching".
  - Hits read by abstract:
    - Weilacher, *LCLs in the Borel hierarchy* (2601.19046): LCLs on free groups.
    - Gao–Jackson–Krohne–Seward (2401.13866): Borel perfect matchings for F(2^{Z^n}), abelian.
    - Gao–Hu–Zou (2608.15422): Borel perfect matchings for graphs of commuting functions.
    - Murray (2612.10338): Borel degree-edge-colorings of bipartite Schreier graphs of two-ended groups.
    - Kastner–Lyons (2310.20047): Baire measurable matchings, non-amenable groups.
    - Bérczi–Imolay–Schweitzer (2608.16464): measurable matroids, bipartite graphings.
    - Bowen–Kun–Sabok and Bernshteyn–Bowen–Weilacher (2606.11558), both already in the sheet.
    - "One-ended spanning trees and definable combinatorics" (2210.14300).
  - None concerns non-bipartite Cayley graphs of non-abelian virtually-Z³ groups, and none contains Theorems H, K,
    K4, B5, O or Z.
- Works citing CJMST: 70, from a public citation index. By title and, for the matching-related ones, by abstract, none
  treats perfect matchings of the tricosm or hexacosm groups. The closest are those listed above, plus *Definable
  Kőnig theorems* (2112.10222) and *Borel versions of the local lemma… finite asymptotic separation index*
  (2308.14941), which are general tools.
- Works citing BKS and Weilacher: both citation indexes refused service from this machine (budget exhausted;
  "Too Many Requests"), so I could not list them. The sheet records its own recheck of December 20, 2026 (all 26
  OpenAlex citers of BKS) and, in the credit of (7), searches of December 2026 of the citers of BKS, Weilacher and
  CJMST. My arXiv keyword searches cover the same topic and found nothing. This limitation is recorded in R5.
- The cited papers themselves: BKS Theorem 1.4 is about bipartite Cayley graphs. Question 1.5 asks about every
  one-ended Cayley graph. Weilacher Theorem 1 gives χ′_B ≤ |S|+1 under asi_B = 1 when no generator has odd order;
  this holds for every S here, since the groups are torsion-free, but it gives no perfect matching. Theorem 2 is for
  abelian groups. Problem 4 asks whether the "+1" is ever tight outside finite extensions of Z; a footnote in v2
  records that Bowen and Weilacher found an affirmative answer in the bipartite case. A perfect matching does not
  give a |S|-edge-coloring, so none of the results audited here bears on Problem 4.

### 5.2 Verdicts on novelty

| Result | Verdict |
|---|---|
| Theorem H, Corollaries H1–H3 (helical columns; hexacosm (w,±2), w ∉ (I+ρ)Z²) | NEW AS FAR AS WE CAN TELL (for c = t², Theorem H is constructor D's Theorem D′) |
| Lemma G, Lemma S, Lemma Sp, Proposition C, Lemma S⁺ (switching through adjacent phases, splicing) | NEW AS FAR AS WE CAN TELL as tools; the gluing over an asi-1 partition follows Weilacher's method |
| Theorem K, Corollary K1 | NEW AS FAR AS WE CAN TELL |
| Theorem K″, Corollary K4 | NEW AS FAR AS WE CAN TELL |
| Theorem K⁺, Corollary K5 | NEW AS FAR AS WE CAN TELL |
| Theorem B‴, Corollaries B4, B5 | NEW AS FAR AS WE CAN TELL (B‴(iv) uses the classical Gallai lemma) |
| Theorem O, Corollary O1 | NEW AS FAR AS WE CAN TELL |
| Corollary Z′ (corrected Z), FIID part, for S with ⟨S_odd⟩ of infinite index | NEW AS FAR AS WE CAN TELL; it answers BKS Question 1.5 for these two one-ended groups |
| Corollary Z′, FIID part, for S with ⟨S_odd⟩ of finite index | KNOWN: BKS Theorem 1.4 with the coset lift (sheet (5)(c)) |
| Corollary Z′, Borel part (⟨S_odd⟩ of infinite index) | NEW AS FAR AS WE CAN TELL |

### 5.3 Coordinator note: (i) Part (a) credit, (ii) Part (b) against the current sheet

**(i) Part (a) credit.** The constructor's STATUS (c.7–8) and ledger row H3 say that Part (a) settles "the hexacosm
example {(e₁t³)^{±1}, (e₁t²)^{±1}}". That is the example of sheet (5)(d). Its proper symmetric subsets
{(e₁t³)^{±1}} and {(e₁t²)^{±1}} generate infinite cyclic groups (`subset_check_out.txt`), so no sheet item covered it
through a subset. The credit is correct and **needs no through-a-subset caveat**. The same holds for the tricosm
example {(e₁t³)^{±1}, (t⁴)^{±1}} of (5)(d) (Corollary K1).

The caveat is needed in one place: the paragraph "*The O2 examples*" (c.655–659). It says all four O2 sets "are now
settled", including the two three-element sets of constructor D's lemma O2. I confirm independently the finding
relayed by the coordinator:

- The hexacosm set {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}} was already Borel-matchable, by sheet (5)(b) applied to the
  tricosm subgroup ⟨(t⁴)^{±1}, (e₁t²)^{±1}⟩. There σ = ρ², e₁t² has relative t-exponent 1, t⁴ has relative exponent 2,
  and t⁴ ∉ ⟨e₁t²⟩. Both the Theorem B″ clause and the exponent-±2 clause apply. Borel-matchability passes from (K,T) to
  (Γ,S): a free Borel action of Γ restricts to a free action of K, and the Schreier graph of T is a spanning subgraph
  of that of S.
- The tricosm set {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}} already had an FIID perfect matching through T =
  {(t⁴)^{±1}, (e₁t⁴)^{±1}}: (4)(b) with f = (h/4) mod 2, or equivalently (5)(c) for ⟨T⟩, in which both elements are
  odd. Corollary K4 adds that it is Borel-matchable.

This is F2. Neither three-element set is mentioned in the proposed sheet text, so F2 changes only constructor_A.md.

**(ii) Part (b) against the current sheet.** The proposed text (c.1014–1048) was written against the sheet with items
(1)–(6). It says "an item placed after (5)", names the new items (N) and (N+1), and says that "(5)(d) and its list of
uncovered examples can be removed". Against commit 7a0d94ee:

- The new items must come after (7), or (5) and (7) must be renumbered.
- "Still open" now refers to "the examples in (5)(d) and (7)(c)", and to (5)(b) applied to subgroups generated by
  subsets.
- (7)(c) contains two statements that the new results change:
  - The family {(et³)^{±1}, (et⁴)^{±1}}, listed as "covered by nothing above" for every cyclic vector e, includes
    n = 2, where it is covered by Corollary K4. The statement must be restricted to n ≥ 4.
  - The Φ₃⊕Φ₆ example {(t⁵)^{±1}, (e₃t⁶)^{±1}, (e₁t⁸)^{±1}}, with the proof-in-brief sentence "to which nothing above
    applies" (sheet 244–245), is now covered (Borel) through each of its three two-element subsets (§4).

The constructor could not have known these points. F4 and §9 give the text against the current sheet.

## §6 Fixes (minor, fully specified)

**F1 (Borel scope in B4, B5, Z).** The mathematics is unchanged; only the statements are restricted. Replace:

1. c.6–8 (STATUS): "(b) PROVED, all of it (Corollary Z: in both groups every finite symmetric generating set is
   Borel-matchable, so the class of (5)(d) is empty)." →
   "(b) PROVED (Corollary Z: in both groups every Cayley graph has an FIID perfect matching, and every finite symmetric
   generating set S with ⟨S_odd⟩ of infinite index is Borel-matchable; in particular every set in the class of (5)(d)
   is Borel-matchable)."
2. c.50 (ledger, B4, B5): "is Borel-matchable" → "has an FIID perfect matching, and is Borel-matchable if ⟨S_odd⟩ has
   infinite index".
3. c.55 (ledger, Z): "every finite symmetric generating set is Borel-matchable, and Cay(Γ,S) has an FIID perfect
   matching" → "for every finite symmetric generating set S, Cay(Γ,S) has an FIID perfect matching, and S is
   Borel-matchable if ⟨S_odd⟩ has infinite index".
4. c.775–777 (Corollary B4, statement): "…is Borel-matchable, and Cay(Γ,S) has an FIID perfect matching." → "…: Cay(Γ,S)
   has an FIID perfect matching, and S is Borel-matchable if ⟨S_odd⟩ has infinite index in Γ."
5. c.778 (B4, proof, first sentence) →
   "If ⟨S_odd⟩ has finite index, Corollary C′ gives the FIID perfect matching (no Borel claim). If ⟨S_odd⟩ has infinite
   index and S fails (ii) or (iii) of Lemma 6.1, then S is covered by Theorem B or Theorem B″ (by the proof of
   Lemma 6.1, under (iv) Theorem B″ fails only if (iii) holds), and is Borel-matchable."
6. c.789–790 (Corollary B5, statement): "every finite symmetric generating set S is Borel-matchable, and Cay(Γ,S) has an
   FIID perfect matching" → "for every finite symmetric generating set S, Cay(Γ,S) has an FIID perfect matching, and S
   is Borel-matchable if ⟨S_odd⟩ has infinite index (for instance if every odd element of S is central)".
7. c.920–925 (Corollary Z) →
   "**Corollary Z (every generating set).** Let Γ be the tricosm or the hexacosm group and S a finite symmetric generating
   set. Then Cay(Γ,S) has an FIID perfect matching. If ⟨S_odd⟩ has infinite index in Γ (in particular, if S is in the
   class of (5)(d)), then S is Borel-matchable.
   *Proof.* If ⟨S_odd⟩ has finite index: Corollary C′. Otherwise, if S fails (ii) or (iii) of Lemma 6.1: Theorem B or
   B″. Otherwise: Corollary B5 (tricosm) or Corollary O1 (hexacosm). □"
8. c.11 "No missing lemma remains." → "No missing lemma remains for target (b). Borel-matchability of the generating sets
   with ⟨S_odd⟩ of finite index that no Borel result covers (e.g. {t^{±1}, (e₁t)^{±1}}) is not claimed."
9. c.1011–1012 (list item 14): add "; Corollary C′ is FIID only".
10. AUDIT.md line 13 repeats the STATUS wording; the coordinator may wish to update it the same way.
11. Proposed sheet text (N+1): see F4 and §9.

**F2 (credit, c.655–659).** Replace the paragraph with:

"*The O2 examples.* The two examples of (5)(d) are settled here and by nothing earlier (their proper symmetric subsets
generate cyclic groups): tricosm {(e₁t³)^{±1}, (t⁴)^{±1}} (Corollary K1) and hexacosm {(e₁t³)^{±1}, (e₁t²)^{±1}}
(Corollary H3). The two three-element sets named in O2 were already covered through subsets by sheet items:

- tricosm {(t³)^{±1}, (t⁴)^{±1}, (e₁t⁴)^{±1}} has an FIID perfect matching by (4)(b) with T = {(t⁴)^{±1}, (e₁t⁴)^{±1}}
  and f = (h/4) mod 2; Corollary K4 adds that it is Borel-matchable (t³ is central, so this goes through Theorem K″,
  Case B, with h = 3 and b = e₁t⁴);
- hexacosm {(t³)^{±1}, (t⁴)^{±1}, (e₁t²)^{±1}} is Borel-matchable by (5)(b) applied to the tricosm group generated by
  T = {(t⁴)^{±1}, (e₁t²)^{±1}} (σ = ρ²; e₁t² has relative t-exponent 1, t⁴ relative t-exponent 2 and t⁴ ∉ ⟨e₁t²⟩);
  Corollaries H1 (c = e₁t², e₁ ∉ (I+ρ)Z²) and K4 give second proofs."

**F3 (citation, c.764–766, and c.48–50, c.71).** "[cited; T. Gallai 1963, see Lovász–Plummer, *Matching Theory*, Ch. 3]"
→ "[cited; Lovász–Plummer, *Matching Theory*, Theorem 3.1.13 (Gallai's Lemma): if G is connected and ν(G−u) = ν(G)
for every vertex u, then G is factor-critical]". Optionally add: "equivalently, by Exercise 3.2.5 or Theorem 5.5.24
there, a finite connected vertex-transitive graph of even order has a perfect matching". The sheet already cites
[LP, Theorem 5.5.24] in (4)(b).

**F4 (sheet text).** Changes to the proposed items (N), (N+1) of c.1014–1048:

1. Numbering: after (7), as one item (8) with parts (a)–(c), rather than "(N)" and "(N+1)" after (5).
2. (N+1), first sentence: restrict the Borel claim as in F1.
3. (N+1)(i): "…and, with an automorphism, every S with an element of t-exponent ±4" is inaccurate. When every odd
   element commutes with the element c of t-exponent ±4, mechanism (i) has zero displacement (Lemma 7.2(iv)). The
   automorphism then leads to Theorem K″, whose routes use odd powers of t and an even element (Cases A–C), not the
   route a^L. Rephrase as in §9, proof in brief of (8).
4. (N), "Method": "an odd a∈S pairs the columns of one type at displacement Δ" describes the adjacent-phase switches
   (cases 3–4). For opposite phases, columns of types 0 and 1 are paired (cases 1–2). Say "for the switches between
   adjacent phases".
5. "(5)(d) and its list of uncovered examples can be removed": keep the characterization in (5)(d) (it is used for
   the statement of (8)) and replace its list of examples. Consequential edits to (4)(a), (7)(c), the proof in brief
   of (7), the header, the Answer box, the credit, "Still open" and the audit record line.

The full text is in §9.

## §7 Remarks

- **R1 (the Borel residue).** For S = {t^{±1}, (e₁t)^{±1}}, all elements are odd. Cay(Γ,S) is bipartite, but the
  Schreier graph of the Bernoulli shift has no measurable 2-coloring: such a coloring f would satisfy f(t²x) = f(x),
  and the even subgroup acts ergodically. So bipartite Borel tools do not apply directly. Whether such S (and the
  other sets with ⟨S_odd⟩ of finite index that no Borel result covers) are Borel-matchable is not settled by
  constructor A, and was not found in the literature searched. It is the exact residue of the Borel question for
  these two groups, and §9 lists it under "Still open".
- **R2 (structure of Corollary Z).** The hexacosm branch uses only B, B″, C′, K, O, O.2 and F0; the tricosm branch
  uses B, B″, C′, B‴(i), K and B‴(iv). Gallai's lemma enters only in B‴(iv), when every odd element is central.
  Theorems H, K″, K⁺ and Corollaries F, K4, K5 are not needed for Z, as the constructor says (c.927–928).
- **R3 (subsets).** With Z′, any subset T ⊆ S that generates a tricosm or hexacosm subgroup K gives S an FIID perfect
  matching, through any isomorphism. It gives a Borel one when ⟨T_odd⟩ has infinite index in K. Isomorphisms here
  preserve the translation subgroup and the parity of h, so the condition is well defined. This simplifies the
  description of the uncovered sets in (7)(c) and in "Still open".
- **R4 (negative controls).** The constructor's `hex_general.py` control and my `switch_O.py break1` change nothing
  when 3 | q, for the reason given in §3.5. My `break2` control (every hop a^{+3}) changes the gadgets only when the
  correct sign σ is −1 at some hop point; `switch_O_sigma.py` lists the cases. It changes nothing for q = 1, q = 3
  and the case k = 5 (L = 1, no hops), nor for q = 7 and q = 9, where every hop point is a lower rung end of P₀. Each
  control fails in every case it changes. Neither control changes the cases q = 3 and q = 9; for those two cases the
  evidence that the checker detects errors comes from the other cases.
- **R5 (searches).** Citation lists for BKS and Weilacher could not be retrieved from this machine (rate limits). If
  the sheet's credit for (8) is to cite a search of the citers of BKS and Weilacher, it relies on the December 2026
  searches recorded in the sheet and in the credit of (7), plus the arXiv searches of §5.1.
- **R6 (Question 1.5).** With Z′, BKS Question 1.5 has a positive answer for the tricosm and hexacosm groups: they are
  one-ended, being virtually Z³. With (4)(a), every Cayley graph of each of the 10 closed flat 3-manifold groups has
  an FIID perfect matching.
- **R7 (target (a) beyond (5)(d)).** H1 is strictly stronger than what (5)(d) needed. For example, the hexacosm set
  {(t³)^{±1}, (e₁t²)^{±1}} (relative to its own group) is covered by H2 and also by K.

## §8 Verdict per numbered result

| Result (constructor_A) | Verdict |
|---|---|
| Lemma 2.1, 2.2, 2.3, 2.4 (incl. negative h(a)) | VALID |
| Theorem H | VALID |
| Corollaries H1, H2, H3, H4 | VALID |
| Lemma G (reproduced from blind_reconstruction_D) | VALID |
| Lemma S, Lemma Sp, Proposition C | VALID |
| Lemma 7.1, Lemma 7.2, Proposition 7.3 | VALID |
| Theorem K, Corollary K1 | VALID |
| Theorem K″, Corollary K4 | VALID |
| Theorem K⁺, Corollary K5 (and the §9 example) | VALID |
| Lemma 10.1 | VALID |
| Theorem B‴ (i), (ii), (iii), (iv) | VALID (F3: citation of Gallai's lemma) |
| Corollary B4 | VALID WITH FIX F1 (Borel only if ⟨S_odd⟩ has infinite index) |
| Corollary B5 | VALID WITH FIX F1 |
| Examples of §10 and §11 (S₀) | VALID |
| Lemma O.1, Lemma S⁺, Lemma O.2 | VALID |
| Theorem O | VALID |
| Corollary O1 | VALID |
| Corollary Z | VALID WITH FIX F1 (FIID for every S; Borel for ⟨S_odd⟩ of infinite index, hence for the whole class of (5)(d)) |
| "The O2 examples" paragraph (c.655–659) | credit to be corrected (F2) |
| Proposed sheet text (N), (N+1) | to be replaced by §9 (F4) |
| Target (a) | PROVED |
| Target (b) (the class of (5)(d)) | PROVED (Borel) |

**Overall: VALID WITH FIXES (F1, F2, F3, F4).**

## §9 Proposed sheet text

All edits are against `problem.tex` at commit 7a0d94ee. The new item is (8), placed after (7). The text uses American
spelling and no first person. "Borel-matchable", h, "odd", "even" and "translations" are as defined in (5).

**9.1 Header, paragraph "Our progress" (sheet 35–37).** Replace the sentence "For the tricosm and hexacosm groups, the
two closed flat $3$-manifold groups not covered otherwise, … (new as far as we can tell)." with:

```latex
Every Cayley graph of each of the $10$ closed flat $3$-manifold groups admits an FIID perfect matching; for the tricosm
and hexacosm groups, the two not covered otherwise, this was not found in the literature, and the Schreier graphs of
their free Borel actions have Borel perfect matchings whenever the odd elements of the generating set generate a
subgroup of infinite index (for instance for the standard generators $\{t^{\pm1},e_1^{\pm1}\}$).
```

**9.2 Answer box (sheet 84–87).** Replace "and the Cayley graphs of the tricosm and hexacosm groups with generators
$\{t^{\pm1},e_1^{\pm1}\}$ admit Borel, hence FIID, perfect matchings, as do those of every group" with:

```latex
every Cayley graph of each of the $10$ closed flat $3$-manifold groups admits one; and Borel, hence FIID, perfect
matchings exist for the Cayley graphs of every group
```

so that the sentence continues unchanged with "$\Z^n\rtimes_\rho\Z$ with $\rho$ of finite order and $\det(I-\rho)$ odd,
with generators $\{t^{\pm1},e^{\pm1}\}$ for a cyclic vector $e$ of $\rho$."

**9.3 Item (4)(a) (sheet 116–117).** Replace "and $8$ of the $10$ closed flat $3$-manifold groups (all but the tricosm
and hexacosm groups)." with:

```latex
and $8$ of the $10$ closed flat $3$-manifold groups (all but the tricosm and hexacosm groups, which are settled
by (8)(c)).
```

**9.4 Item (5)(d) (sheet 140–141).** Replace the sentence "Examples with $|S|=4$ covered by nothing above: … in the
hexacosm group." with:

```latex
Every such set is Borel-matchable, by (8)(c); this includes $\{(e_1t^3)^{\pm1},(t^4)^{\pm1}\}$ in the tricosm group and
$\{(e_1t^3)^{\pm1},(e_1t^2)^{\pm1}\}$ in the hexacosm group, to which no other statement of (5) applies.
```

**9.5 Item (7)(c) (sheet 171–177) and its proof in brief (sheet 244–245).** In (7)(c), replace "and (4)(a), (4)(b), (a)
and (5)(b), applied to $\langle T\rangle$ (for (5)(b) through an isomorphism that maps translations to translations),
pass to $S$." with

```latex
and (4)(a), (4)(b), (a), (5)(b) and (8), applied to $\langle T\rangle$ (for (5)(b) and (8) through an isomorphism that
maps translations to translations), pass to $S$.
```

and replace the last two sentences, from "Examples covered by nothing above:" to the end of the item, with

```latex
For $n\ge4$ and every cyclic vector $e$ of $\rho$, the set $\{(et^3)^{\pm1},(et^4)^{\pm1}\}$ is covered by nothing above
(for $n=2$ it is covered by (8)). For $\Phi_3\oplus\Phi_6$, where $\Gamma$ is not generated by two elements because
$\Z^4$ is not a cyclic $\Z[\rho]$-module, the generating set $\{(t^5)^{\pm1},(e_3t^6)^{\pm1},(e_1t^8)^{\pm1}\}$ is
Borel-matchable through each of its three two-element subsets, by (8).
```

In the proof in brief of (7), replace "Its three two-element subsets generate a hexacosm group, with relative
$t$-exponents $5,6$, and two tricosm groups, with relative $t$-exponents $5,8$ and $3,4$, to which nothing above
applies." with

```latex
Its three two-element subsets generate a hexacosm group, with relative $t$-exponents $5,6$, and two tricosm groups,
with relative $t$-exponents $5,8$ and $3,4$; in each of these subgroups the subset is a generating set of the kind
described in (5)(d), so (8)(c) applies to it.
```

**9.6 New item (8)** (after (7), before `\end{itemize}`):

```latex
\item[(8)] \emph{The tricosm and hexacosm groups: every generating set.} Let $\Gamma$, $t$, $e_1$, $h$, odd and even
elements, translations and Borel-matchability be as in (5), and let $S_{\mathrm{odd}}$ be the set of odd elements of
$S$.
(a) In the hexacosm group, every $S$ containing an element $(w,2)$ with
$w\notin(I+\rho)\Z^2=\{(x,y):x+y\equiv0\pmod 3\}$ is Borel-matchable. Hence, with (5)(b), in both groups every $S$
containing an element of $t$-exponent $\pm2$ is Borel-matchable; for example $\{(e_1t^3)^{\pm1},(e_1t^2)^{\pm1}\}$ in
the hexacosm group.
(b) In both groups, $S$ is Borel-matchable if it contains an element $c$ with $h(c)=\pm2m$, $3\nmid m$, and an odd
element that does not commute with $c$, or if it contains an element of $t$-exponent $\pm4$; for example
$\{(e_1t^3)^{\pm1},(t^4)^{\pm1}\}$ in the tricosm group. In the tricosm group, $S$ is Borel-matchable if it contains an
odd element $a$ with $3\nmid h(a)$ and an even element that does not commute with $a$, or a central odd element $a$
such that $a$ and the even elements of $S$ generate a subgroup of finite index. In the hexacosm group, $S$ is
Borel-matchable if it contains $t^q$ for some odd $q$ and an element of $t$-exponent in $6\Z\setminus\{0\}$ that is not
central.
(c) In both groups, for every finite symmetric generating set $S$ the graph $\mathrm{Cay}(\Gamma,S)$ has an FIID
perfect matching, and $S$ is Borel-matchable whenever $\langle S_{\mathrm{odd}}\rangle$ has infinite index in $\Gamma$;
in particular every generating set described in (5)(d) is Borel-matchable. With (4)(a), every Cayley graph of each of
the $10$ closed flat $3$-manifold groups has an FIID perfect matching.
```

**9.7 Proof in brief of (8)** (a new paragraph after that of (7)):

```latex
(8): as in (5), with three changes. First, the phases are switched one step at a time: for a family of rung matchings
$P_r$, $r\in\Z/q$, with $L_kP_r=P_{r+h(k)}$, it suffices to switch from $P_r$ to $P_{r\pm1}$ inside a bounded
neighborhood of an arbitrary finite set; consecutive switches are spliced, and the resulting local modifications are
glued along the Borel partitions of \cite{CJMST} as in (5). Second, the columns may be helical: for $c=(w,2m)$ with
$3\nmid m$, $c^3=t^{6m}$ is central, so every element of $\Gamma$ acts on the cosets of $\langle c\rangle$ with offsets
of period $3$. For (a), the switches between adjacent phases pair the columns of one type at displacement
$\Delta=(I+\rho)A_0-w$, where $(A_0,1)=ac^{-(h(a)-1)/2}$ for an odd $a\in S$, and $\Delta\notin(I+\rho)\Z^2$ when
$w\notin(I+\rho)\Z^2$. For the first statement of (b), the $4m$ phases of $c$-rungs are switched along the closed route
$a^L$, $L=2m/\gcd(2m,h(a))$, through the other column types; its displacement can be made non-zero if and only if
$ac\neq ca$. If every odd element of $S$ commutes with an element $c$ of $t$-exponent $4$, then $c$ is the fourth power
of an element $(u,1)$, an automorphism that fixes $\Z^2$ maps $t^4$ to $c$, and the displacement comes from an even
element of $S$, along routes made of that element and odd powers of $t$. Third, the column generator may be odd. In
the tricosm group an odd $a$ with $a^3$ central gives two phases, switched by a pairing of the $a$-columns by even
elements of $S$; when $a$ is central, the pairing comes from a perfect matching of a finite connected Cayley graph of
even order, which exists by Gallai's lemma \cite[Theorem~3.1.13]{LP} (see also \cite[Exercise~3.2.5]{LP}). In the
hexacosm group an odd $a=(u,q)$ is conjugate to $t^q$ by a translation when $3\nmid q$ or $u\in2\Z^2$, and for a
non-central $b=(w,6k)\in S$ the $2q$ phases of $t^q$-rungs are switched by the routes $b^L$, from height $0$, and
$b^{-L}$, from height $3q$, $L=q/\gcd(q,6k)$, with hops of three positions on the other column types; the two
orientations of a switch use different bridging columns. For (c): if $\langle S_{\mathrm{odd}}\rangle$ has finite index,
(5)(c) applies. Otherwise $S$ is covered by the first two conditions of (5)(b), or it is a generating set of the kind
described in (5)(d); such a set satisfies, in the tricosm group, the first condition of (b) or one of the two
conditions of (b) for the tricosm group, and in the hexacosm group the first condition of (b) or, after conjugation by
a translation, the condition of (b) for the hexacosm group.
```

**9.8 Credit** (a new paragraph after the credit for (7), sheet 271):

```latex
(8)(a), (8)(b) and the Borel statement of (8)(c) were not found in the literature (searches of December 2026: arXiv
keyword searches and the works citing \cite{CJMST}, together with the searches of the works citing \cite{BKS} and
\cite{Wei} recorded for (7)). The FIID statement of (8)(c) is new in the same sense for generating sets whose odd elements
generate a subgroup of infinite index; for the other generating sets it is (5)(c), a direct consequence of
\cite[Theorem~1.4]{BKS}. For these two one-ended groups, (8)(c) answers Question~1.5 of \cite{BKS}. Gallai's lemma is
classical \cite[Theorem~3.1.13]{LP}. The question of \cite[Problem~4]{Wei} on edge colorings is not settled by (8).
```

**9.9 "Still open" (sheet 273–278).** Replace the whole paragraph with:

```latex
\noindent\emph{Still open:} Question~1.5 of \cite{BKS} in general, that is, for one-ended amenable groups and generating
sets not covered by (1), (2), (4), (5), (7), (8), the abelian case \cite{Wei} or the bipartite case \cite{BKS}; the
smallest uncovered examples include $BS(1,2)$ with generators $\{a^{\pm1},t^{\pm1}\}$ and the examples in (7)(c). For
the groups of (7) with $n\ge4$, the uncovered generating sets are those to which none of (4)(a), (4)(b), (7)(a) and (8)
applies, either to $S$ or to the subgroup generated by a subset of $S$; for $n\ge4$ the analogues of the $t^{\pm2}$ and
exponent-$\pm2$ statements of (5)(b) are also open. In the tricosm and hexacosm groups every Cayley graph has an FIID
perfect matching, by (8)(c), but Borel-matchability is open for the generating sets whose odd elements generate a
subgroup of finite index and to which no Borel statement of (5) or (8) applies, for example $\{t^{\pm1},(e_1t)^{\pm1}\}$.
(Two-ended groups are settled by (6).)
```

**9.10 Audit record line (sheet 284–287).** Before the final period, append:

```latex
; items (5)(d) and (8): \texttt{targets/fiid-o2/AUDIT.md} (constructor A, hostile audit A and blind reconstruction A)
```

No new bibliography entries are needed (\cite{LP}, \cite{CJMST}, \cite{BKS} and \cite{Wei} are present). Optional, for
the American spelling of the sheet: "edge colourings" at sheet 258 and 262 → "edge colorings".

Sentence-by-sentence check of the constructor's (N) and (N+1) against this text:

- (N), first two sentences: correct, and kept in (8)(a).
- (N), "Method": correct for the adjacent-phase switches. It is restated with that qualification in 9.7.
- (N+1), first sentence: overstated (F1). Corrected in (8)(c).
- (N+1), the general description of switching and splicing: correct, and kept in 9.7.
- (N+1)(i): correct except the clause on t-exponent ±4 (F4, item 3). Corrected in 9.7.
- (N+1)(ii) and (iii): correct. Kept in 9.7, with Gallai's lemma cited precisely (F3).
- (N+1), last sentence: correct. Kept in the last sentences of 9.7.
- "(5)(d) and its list of uncovered examples can be removed": replaced by 9.4, because the characterization in (5)(d)
  is used by (8)(c) and by the proof in brief of (7) (9.5).

## 10. Confirmation of version 2 (09:51–09:56 PT)

**Verdict: CONFIRMED WITH REMARKS.** F1–F4 are applied exactly as specified. The new remark is correct and claims
nothing beyond what I verified. Nothing else in the mathematics changed. The two remarks below (V2-R1, V2-R2) are
optional wording points that do not affect correctness. §9 needs no change.

Version checked: `targets/fiid-o2/constructor_A.md` version 2, md5 c43bfcaa0db59f0130e710f16db99cc2, 1045 lines
(commit e4805800). It was compared by `diff` with the version audited above (md5 326487503f4ab8747eb7d9028590460f,
1048 lines, taken from commit 130211cc with the read-only `git show`). Both copies are in `/tmp/hostA_o2/`. In this
section, "v2 NNN" refers to version 2.

Reading record:
- 09:51 v2 md5, line count and header checked.
- 09:52 v1 extracted from commit 130211cc and diffed: 16 hunks.
- 09:52–09:55 every hunk read. v2 lines 1–90, 770–830 and 915–960, and 966–1045 read in full.
- 09:55 searches of v2 for remaining unrestricted Borel claims. Mechanical check that each replacement text of §6
  occurs verbatim in v2 (whitespace normalized) and that the old phrases are gone: all 16 texts present, all 5 old
  phrases absent.
- 09:55 the statements of Lovász–Plummer quoted in §1 re-read. The sheet re-checked: md5
  3b3a88c3c0abbe3074d05d1c109c034e, 315 lines, no commit since 7a0d94ee.
- 09:55–09:56 this section written.
- Not opened: any blind file of `fiid-o2`, including `blind_reconstruction_B.md` and `code_blind_B/`, which are now in
  the checkout.

**1. F1, everywhere.** The 16 hunks are:

| v1 → v2 lines | Change | Check |
|---|---|---|
| 4a5–9 | version header | accurate ("No other change to the mathematics") |
| 7–11 → 12–18 | STATUS (b) and the c.11 sentence | F1 items 1 and 8, verbatim |
| 49–50 → 56–57 | ledger rows 10.1/B‴ and B4/B5 | F1 item 2 and F3, verbatim |
| 55 → 62 | ledger row Z | F1 item 3, verbatim |
| 70–71 → 77–81 | §0 readings: Gallai citation; note on what was read for v2 | F3 |
| 655–659 → 665–674 | "The O2 examples" | F2, verbatim |
| 764–766 → 779–782 | Gallai's lemma, citation | F3, verbatim |
| 768 → 784–786 | alternative via Exercise 3.2.5 / Theorem 5.5.24 | F3 (optional part), verbatim |
| 776 → 794–795 | Corollary B4, statement | F1 item 4 (see V2-R2) |
| 778 → 797–799 | Corollary B4, proof, first sentence | F1 item 5, verbatim |
| 789–790 → 810–812 | Corollary B5, statement | F1 item 6, verbatim |
| 921–922 → 943–945 | Corollary Z, statement | F1 item 7, verbatim |
| 924–925 → 947–948 | Corollary Z, proof | F1 item 7, verbatim |
| 929a953–958 | Remark on the Borel residue | see 3 below |
| 1012 → 1041 | list item 14 | F1 item 9, verbatim |
| 1016–1048 → 1045 | proposed sheet text | F4: "Superseded by audit_hostile_A.md §9" |

The remaining unconditional "Borel-matchable" statements in v2 belong to results with their own hypotheses: H, H1–H3,
G/C, K, K1, K″/K4, K⁺/K5, B‴, O, and O1, which is restricted to (ii)–(iv), i.e. the class of (5)(d). None of their
proofs uses Corollary C′, so F1 does not touch them. The unchanged proof of B5 supports the new statement. Its first
branch is B4 as restricted. In its second branch every odd element is central, so ⟨S_odd⟩ ⊆ ⟨t³⟩ has infinite index,
and B‴(iv) gives Borel. The proof of Z is the corrected chain C′ / B, B″ / B5, O1. The titles "Corollary B5 (tricosm:
every generating set)" and "Corollary Z (every generating set)" are accurate, because the FIID statement covers every
generating set; they match F1 item 7. F1 item 10 concerns the coordinator's `AUDIT.md` and is not checked here.

**2. F2, F3, F4.** F2 and F3 are verbatim. Also checked: the alternative added at v2 784–786 follows from both cited
results. By Exercise 3.2.5, a connected vertex-transitive graph is factor-critical or has a perfect matching, and a
factor-critical graph has odd order. By Theorem 5.5.24, for even order it is elementary bipartite, which has a perfect
matching by definition, or bicritical: for an edge uv, a perfect matching of G − u − v plus uv is one of G. G_F is
finite, connected, vertex-transitive and of even order (v2 776–778), so either route applies. F4: v2 1043–1045 defers
to §9, and the header says so.

**3. The new remark (v2 953–957).** Correct, and it claims nothing beyond R1 of §7, which I verified. It leaves out
R1's clause on the literature, which only weakens the claim. Check:
- Every element of S = {t^{±1}, (e₁t)^{±1}} is odd, so h mod 2 properly 2-colors Cay(Γ,S).
- A measurable proper 2-coloring f of the Schreier graph of the Bernoulli shift would satisfy f(g·x) = f(x) a.e. for
  every even g, because an even element is a product of an even number of elements of S.
- The Bernoulli shift restricted to any infinite subgroup is mixing, hence ergodic. So f is a.e. constant, which
  contradicts f(t·x) ≠ f(x).
- "Bipartite Borel tools do not apply directly" is a hedged statement, and the open question is stated as not settled.

**4. Nothing else changed.** All lines outside the 16 hunks are identical to the audited version. So Lemmas 2.1–2.4,
Theorem H, Corollaries H1–H4 and every other result listed in §8, with their proofs, the examples of §§10–11, and the
numerical claims of §5 and §12 are byte-identical to what §§2–4 verified. The only exceptions are the statements of
B4, B5 and Z and the proof lines of B4 and Z listed above. My §8 verdicts therefore stand. With F1 applied, Corollaries
B4, B5 and Z are now VALID as stated.

**Remarks (optional, wording only):**
- **V2-R1.** In the new remark, the step from "f(t²x) = f(x)" to "the even subgroup acts ergodically" needs one more
  link. Either f is invariant under every even element, or ⟨t²⟩ already acts ergodically. Suggested: "(such a coloring
  f would satisfy f(gx) = f(x) for every even g, for instance g = t², and the even subgroup acts ergodically)". The
  same applies to R1 of §7, from which the sentence was taken.
- **V2-R2.** The statement of Corollary B4 (v2 793–795) is not a complete sentence; my F1 item 4 replacement produced
  this. Suggested: "In the tricosm group, let S be a finite symmetric generating set that contains an odd element outside
  ⟨t³⟩ (i.e. a non-central odd element). Then Cay(Γ,S) has an FIID perfect matching, and S is Borel-matchable if
  ⟨S_odd⟩ has infinite index in Γ."

**§9 sheet text: no change needed.** The sheet is unchanged since 7a0d94ee, against which §9 was written. §9 already:
- uses the restricted Borel scope ((8)(c));
- cites Gallai's lemma as [LP, Theorem 3.1.13], with Exercise 3.2.5;
- names {t^{±1}, (e₁t)^{±1}} as the open Borel case in "Still open", in agreement with v2's remark.

None of the results that §9 relies on (H, K, K4, B‴(i), B‴(iv), O, O1 and Z as corrected) changed in v2.
