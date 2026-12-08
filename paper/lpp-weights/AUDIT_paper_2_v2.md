# Paper audit 2 (version 2): lpp-weights (N211)

- **Paper:** `paper/lpp-weights/main.tex` / `main.pdf`, "Exponentially many maximal paths in directed last-passage percolation with countable or unbounded weights", **version 2** (29 pp.), commit 195c487c.
- **md5 checked:** `main.tex` 3161a08918954b1e80164f5a5629a9fb (matches), `main.pdf` d6f6046ef005c941335ff42a36d96f8c (matches).
- **Independence:** independent of paper audit 1 v2 (not read).
- **Status:** COMPLETE
- **Verdict:** **PASS WITH FIXES**, with 2 required fixes, both wording only: R1, the abstract's converse sentence must restore "$\E|\omega_0|<\infty$ and"; R2, Remark 9.14 must be labelled as a sketch. No mathematical error was found in Theorem 1.1, Theorem C, Section 9 or Remark 7.2; build and code reproduce exactly. Details in §H.

Sections: A build/metadata/code; B literature; C independent re-derivation; D own numerics; E consistency with version 1; F name scan; G STATUS item by item; H fixes and verdict.

## A. Build, metadata, author line, acknowledgment, code

- **md5 at start:** `main.tex` 3161a08918954b1e80164f5a5629a9fb and `main.pdf` d6f6046ef005c941335ff42a36d96f8c, as assigned; HEAD is 195c487c.
- **Fresh build:** `main.tex` copied alone to `/tmp/audit2v2_build/`; four `pdflatex -interaction=nonstopmode -halt-on-error` passes at `nice -n 10`, all exit 0. The log has no warning, no undefined reference or citation, no over/underfull box, no rerun request (`rerunfilecheck`: `main.out` unchanged); the pass-3 and pass-4 terminal outputs are identical.
- **PDF identity:** the fresh PDF has the same size (525702 bytes) as the committed one and is **byte-identical after normalising `/CreationDate`, `/ModDate` and `/ID`** (72 raw differing bytes, all in those fields). `pdfinfo`: **29 pages**, Title = paper title, Author "Curated by Paata Ivanisvili", Creator and Producer empty, no XMP stream. The usual TeX-engine banner (`PTEX.Fullbanner`) is present in the PDF trailer; it is not visible text and names no company.
- **Author line:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders as "Curated by Paata Ivanisvili" (checked in `pdftotext`); `pdfauthor` is the same.
- **Acknowledgment:** the unnumbered section "Acknowledgments" (l. 1003–1005, p. 28) contains the single mandated line; it is the only place where software tools are named, in `main.tex` and in the PDF text (also checked in all decompressed PDF streams: one occurrence each, the acknowledgment page). The only other "software" words in the paper are the names of the accompanying scripts in §10, which is appropriate.
- **Numbering:** extracted from the fresh `main.aux`; it agrees with the STATUS numbering map (Definition 9.1, Lemmas 9.2–9.3, Definition 9.4, Lemma 9.5, Definition 9.6, Lemmas 9.7–9.9, Remark 9.10, Theorem 9.11, Remark 9.12, Theorem 9.13, Remark 9.14; equations (5), (6); Remark 7.2 = `rem:reduction`; Question 11.1 = `q:nonint`; Tables 1–4).
- **Code rerun** (copies of `code/*.py` in `/tmp/audit2v2_code/`, `taskset -c 0,1`, `nice -n 10`, `timeout 600`, commands of `code/RUNS.txt`):

| command | runtime | result |
|---|---|---|
| `lower_tail.py validate` | < 1 s | byte-identical to `lower_tail_validate.txt` (900 boxes, 0 mismatches in C and MT) |
| `lower_tail.py heavy15,heavy11,bern 50,100,200,400 4000 2027` | 43 s | byte-identical to `lower_tail_output.txt` |
| `count_paths.py validate` | < 1 s | byte-identical |
| `propB_mechanism.py` | 5 s | byte-identical |
| `count_paths.py ... 4000 2026` | 79 s | byte-identical |
| `surgery_check.py` (4 runs) | ≈ 200 s | byte-identical (details below) |

- `surgery_check.py` (none 5000, nog3 2000, sep2 2000, boxR 5000; seed 2026; its 6-process pool confined to 2 cores): about 200 s in total; the concatenated output is **byte-identical** to `surgery_output.txt` (transformation (3): 30000 instances, Σ|S| = 47053, 0 violations; the three broken variants are caught as in Table 2).
- **Tables vs outputs** (`code_audit2_v2/check_tables.py`, parses the LaTeX tables and the regenerated outputs): **Table 4: 60/60 entries agree**; Table 1: 96/96; Table 3: 18/18 (rounded as printed). The brute-force routine of `lower_tail.py validate` enumerates all paths and counts turns directly, so it is independent of the dynamic program it validates. The laws of Table 4 are as described: with P(k ≥ j) = j^{−α}, E k = Σ j^{−α} < ∞ and E k² = Σ (2j−1) j^{−α} = ∞ for α ∈ {1.5, 1.1}; the sampler `floor(V^{-1/α})`, V uniform on (0,1], has exactly this law. The text after Table 4 (MT/n near 0.3; 1% quantile and minimum increasing in n; κ of the proof much smaller) matches the numbers.

**A: PASS.** Clean four-pass build; PDF identical up to dates and /ID; 29 pp.; metadata, author line and acknowledgment as required; all of `code/` (including `lower_tail.py` and Table 4) reproduces byte for byte.

## B. Literature, credit, bibliography

- **DKNPS.** Checked against the source and the PDF of arXiv:1801.05777v1 (downloaded to /tmp). The quoted sentence ("Similarly, the argument may extend to countable sets Θ, and even to unbounded random variables under some mild moment assumptions.") and the next sentence ("In order to highlight as much as possible the ideas in this paper, …") are verbatim, in §1 on p. 2, just before the paragraph "Notation". The footnote's numbering is correct (one shared counter): Theorems 1–2, Propositions 3–4, Corollary 5, Lemma 6 (multi-valued map principle), Definition 7, Lemma 8, Lemmas 9–10, Definition 11, Lemma 12; Claim 1 lies in the proof of Lemma 9 and Claim 2 in the proof of Theorem 2. (Two later remarks, 13 and 14, are not used.) The new pointer in §1.5 to [DKNPS, Proposition 3] (the absolute lower bound for W_max) is correct. Crossref: doi:10.1214/19-AOP1419, Ann. Probab. 48 (2020), no. 5, 2176–2188, authors as listed.
- **Nakajima.** Read in the arXiv source of arXiv:1709.03647v3 (in /tmp only). Definition 1 ("useful", after van den Berg–Kesten): E τ_e < ∞ and F(F⁻) < p_c(d) if F⁻ = 0, < p⃗_c(d) otherwise. Theorem 1 (`thm:number`, the first `thm` environment; theorems are numbered consecutively): d ≥ 2, F useful with an atom ⇒ liminf_N N⁻¹ log #𝕆_N > c a.s., where 𝕆_N is the set of self-avoiding optimal paths from 0 to Ne₁. The method is the van den Berg–Kesten resampling argument. The paper's paragraph (l. 149) states exactly this (finite mean, bottom mass below a percolation threshold, self-avoiding, almost surely, no rate), and its comparison "the tail that repels optimal paths … is only assumed to be integrable" is fair: Theorem 1 of [Nak] assumes only E τ_e < ∞. Crossref: doi:10.1007/s10955-018-2179-6, J. Stat. Phys. 174 (2019), no. 2, 259–275, matching the arXiv journal reference.
- **Other items** (Crossref bibliographic queries, all fields compared; output in /tmp): [CPV] J. Stat. Phys. 131 (2008) no. 2, 357–379 ✓ (doi:10.1007/s10955-008-9506-2); [CGGK] Ann. Appl. Probab. 3 (1993) no. 4, 1151–1169 ✓; [GK] Ann. Appl. Probab. 4 (1994) no. 1, 76–107 ✓; [GGM] Ann. Probab. 45 (2017) no. 6A, 4071–4100 ✓ (doi:10.1214/16-AOP1158; its arXiv abstract, arXiv:1312.2571, says N_n^{1/n} converges a.s. to a positive deterministic constant on the percolation event, as the paper says); [KS] Braz. J. Probab. Stat. 24 (2010) no. 2, 300–320 ✓; [Lac] Electron. J. Probab. 17 (2012), 1–17 ✓ (doi:10.1214/EJP.v17-1761; the article number 41 is not in Crossref and the publisher page was not reachable from here; it is unchanged since version 1, whose second paper audit confirmed it on the article); [Mar02] Stochastic Process. Appl. 98 (2002) no. 1, 43–66 ✓; [Mar06] no DOI; the journal's own page lists "Last-Passage Percolation with General Weight Distribution, J.B. Martin, 2006, v.12, Issue 2, 273–299", with an abstract beginning "We survey …", so "a survey" (l. 72) is accurate ✓; [Zha] arXiv:1905.12819v1, title and year ✓. Its abstract announces a phase transition between the subcritical and the critical case on the square lattice; the paper's one-line description (the critical case p_c = ½) is fair.
- **Works citing DKNPS** (OpenAlex, 6 records): Nakajima, *Divergence of shape fluctuation for general distributions in first-passage percolation* (AIHP 2020); Fukushima–Junk, *Number of paths in oriented percolation as zero temperature limit of directed polymer* (PTRF 2022; Bernoulli environments only, per its abstract); a graph-theory preprint on the number of shortest paths in graphs (2023); a survey of Kesten's work (PTRF 2021); a note on a continuum model of directed first-passage percolation (2021); a thesis on polymer adsorption (2021). **None of them extends DKNPS to countable or unbounded weights, or proves a turn-density statement under a weak lower tail.** The 7 works citing [Nak] (OpenAlex) concern FPP geodesics, limit shapes and [Zha]; none counts maximal paths in LPP.
- **Own search** (arXiv API: abstracts containing "number of maximal paths" return DKNPS and one unrelated paper on Cayley graphs; "number of optimal paths" returns [Zha], [Nak] and two unrelated network papers; searches on maximal paths, turns and percolation return nothing new; Crossref and OpenAlex as above): **no prior written extension of DKNPS and no prior proof of Theorems 9.11/9.13 found.** The novelty sentence of §1.5 ("As far as we can tell …") is appropriately hedged and consistent with this.
- **Two optional additions** (not required): Hambly–Martin, *Heavy tails in last-passage percolation*, Probab. Theory Related Fields 137 (2007), 227–275 (doi:10.1007/s00440-006-0019-0), for the sentence "In last passage, large weights attract maximal paths" (l. 149); and Fukushima–Junk (PTRF 2022, doi:10.1007/s00440-022-01130-3) next to [GGM, Lac] in the oriented-percolation sentence.
- **Credit.** §1.5 credits the question to DKNPS, describes accurately what the first version contained (checked against commit 724d6d11: Corollary 1.1 = the equivalence under E e^{tω₀⁻} < ∞; Remark 10.2 = the reduction with E e^{t₀ω₀⁺} < ∞ in part (a) and a sketched part (b), so "in a slightly weaker form" is exact; Question 10.1; "the smallest missing lemma … is (M) under E e^{t₀ω₀⁺}<∞ and Eω₀⁻<∞"), and names Theorems 9.11 and 9.13 as the new ingredients of Theorem C.

**B: PASS** (two optional citations suggested).

## C. Independent re-derivation of the new core

I re-derived every step below from the statements in `main.tex`, before comparing with the upstream files; my machine checks are in `code_audit2_v2/`.

### C.1 Section 9.1: profiles, chords, families (Lemmas 9.2, 9.3, 9.5, 9.7)
- **Lemma 9.2.** (a) For a chord (s,t), its type is read off u_t, its height is g(t), and s = max{h < t : g(h) = g(t)}, so t determines the chord. (b) Two lower chords of height w with s < s' sharing an inner index force s' ∈ I(s,t), hence g(s') > w, which is impossible; so s = s' and then t = t'. (c) Each transverse step u_t whose value g(t) is not a new running minimum is the right end of exactly one lower chord (s = last earlier visit of g(t); g > g(t) in between by the choice of s). The new running minima number −min g, so there are b + min g lower chords; symmetrically a − max g upper chords; total N − (max g − min g). Comparing the positions of the argmin and the argmax gives max g − min g ≤ max(a,b). ✓
- **Lemma 9.3.** The first maximiser h of g on [s,t] of a short lower chord is an inner index with u_h an i-step and u_{h+1} transverse, i.e. a turn where g has a strict local maximum. The lower chords assigned to h are distinct, so by 9.2(b) they have distinct heights w with 1 ≤ g(h) − w ≤ L/2 ≤ (m−1)/2. Upper chords go to strict local minima; a turn where two different transverse steps meet receives nothing. ✓
- **Lemma 9.5.** Every substitution σ_{k−1} → σ*_k → σ_{k+1} swaps two unit steps (for a lower chord σ*_k = σ_{k−1} + γ_{k/2+1} and σ_{k+1} − σ*_k = e_i). φ takes the values w−1, w (alternately) and w−2 at σ*_k (respectively w+1, w, w+2 for an upper chord), and lies on the side of w opposite to π's inner profile; so the 3L/2 − 2 sites are distinct and avoid π. Since Σγ + (L/2)e_i = π_t − π_s, the families end at π_t. **(c) mixed case:** a shared inner index h gives w+1 ≤ g(h) ≤ w'−1, so max V = w < w' = min V'. Same type and a shared inner index give w ≠ w' (9.2(b)), hence |w − w'| ≥ 3 under the congruence, and V ∩ V' = ∅. Disjoint inner index sets give disjoint levels. ✓
- **Lemma 9.7.** g > w after s_w (otherwise g would return to w before N, since g(N) > w); L_w ≥ g(N) − w (1-Lipschitz); g(s_w) = w gives injectivity. φ on Z_w takes the values w−1, w and w−2 and lies below g ≥ w+1 on the levels s_w+1..N; congruent distinct w differ by ≥ 3; |Z_w| = L_w + ⌊(L_w−1)/2⌋ ≤ 3L_w/2; the spliced sequence is a directed path from 0 with N+1 sites. ✓
- **Machine check** (`code_audit2_v2/chords_check.py` → `chords_check_output.txt`, my own code written from the statements): **all** directed paths in d = 2 with N ≤ 16 steps (262140 path–direction pairs) and 25500 random paths in d = 3, 4: **0 failures** of 9.2(a)(b)(c), of 9.3 for every m, and of 9.5/9.7 (all members, or 256 random members for |J| > 10, are directed; the spliced paths are directed; the site counts are exact; Z avoids π; families with congruent heights are disjoint: 3.57·10⁶ pairs in d = 2, plus 1.56·10⁵ final-family pairs). Pairs with heights **not** congruent mod 3 intersect in 1.0·10⁶ cases (d = 2), so **the mod-3 restriction is needed**, as hostile audit B found.

### C.2 Section 9.2: Lemmas 9.8 and 9.9
- **Lemma 9.8.** A minimal subcover of U by atypical intervals of length ≥ m has no nested pair, so left and right endpoints increase together. If I_k ∩ I_{k+2} ≠ ∅ then I_{k+1} ⊂ I_k ∪ I_{k+2}, contradicting minimality, so the odd- and the even-indexed subfamilies are each pairwise disjoint and one of them has length ≥ |U|/2. Fixed disjoint intervals of total length ℓ are all atypical with probability ≤ e^{−c₊ℓ} (independence plus the last statement of Lemma 2.3, valid for every N). A disjoint family is coded by 2q ≤ 2M/m marked endpoints, giving ≤ e^{2MH(1/m)} ≤ e^{c₊εM/4} families; the union bound gives e^{−c₊εM/4}. ✓ (I also rechecked the last statement of Lemma 2.3, which needs only E e^{t₀ω₀⁺} < ∞ and E|ω₀| < ∞: the dominated-convergence bound (e^{λω}−1)/λ ≤ |ω| for ω ≤ 0 and ≤ (2/t₀)e^{t₀ω} for ω > 0.)
- **Lemma 9.9.** ε_K = E(−K−ω₀)⁺ = ∫_K^∞ P(ω₀ < −u)du → 0 is exactly E ω₀⁻ < ∞. Δ̃_K → Δ by dominated convergence (|ω̃ − ω̃'| ≤ |ω − ω'|), and E e^{t₀|ω̃|} ≤ e^{t₀K} + E e^{t₀ω₀⁺}, so the two-sided Chernoff bound applies to the truncated law. Y(s,t) = Σ_{k∉J} ω_{σ_k} + Σ_{k∈J} max(ω_{σ_k}, ω_{σ*_k}) because the choices at the even indices are free, and Y ≥ Ỹ − Σ_Z D_z. With Δ̃_K ≥ Δ/2 and τ = Δ/24, E Ỹ = (L−1)Eω̃ + (L/2 − 1)Δ̃_K ≥ (L−1)Eω₀ + (L−2)Δ/4 ≥ (L−1)(Eω₀ + 3τ) needs 2(L−2) ≥ L−1, true for L ≥ 4; in (b), with |J_w| ≥ (L_w − 2)/2, the analogue needs L_w ≥ 4, which m₂ ≥ 4 guarantees. Markov with |Z| = 3L/2 − 2 ≤ 3(L−1)/2 gives 3ε_K/(2τ). The two events give η/2 + η/2. ✓

### C.3 Theorem 9.11 (Lemma (M)) and Theorem 9.13 (M′)
- **9.11, Step 1.** min(a,b) ≥ min(n/d, βn) ≥ β'n chords; fewer than (m/2)κn ≤ β'n/4 are short (Lemma 9.3, κ ≤ β'/(2m)); an untypical long chord has I(s,t) atypical of length ≥ m − 1 ≥ m₁, so t − 1 ∈ U, and t ↦ chord is injective; on ℛ more than β'n/2 typical long chords remain, and the chosen residue class has |𝒞*| ≥ β'n/6. 𝒞 is deterministic and ℛ, 𝒞* are functions of the weights on π. **Conditioning (flagged item 3):** for a fixed Q of congruent long chords, the Y(s,t), (s,t) ∈ Q, depend on pairwise disjoint site sets disjoint from π, so P(ℛ ∩ {𝒞* = Q} ∩ ⋂{Y < …}) = P(ℛ ∩ {𝒞* = Q})·∏P(Y < …) ≤ P(ℛ ∩ {𝒞* = Q}) e^{−|Q|}. The events {𝒞* = Q} are disjoint, and on ℛ they have |Q| ≥ β'n/6; summing gives (5). ✓ **Step 2.** At most d(d−1)^j C(n−1, j) paths with j turns; Σ_{j<κn} C(n−1, j) ≤ e^{nH(κ)} (F2 is correct); the per-path rate c* = min(c₊ε/4, β'/6) is fixed before κ, so H(κ) + κ ln(d−1) ≤ c*/2 and κ ≤ c*/4 close the union bound. ✓ The constants coincide with constructor B §5 (checked), and κ ∈ (0, ½] as (M) requires.
- **9.13.** g(N) = 2x_i − N > (1−2β)N ≥ 3N/4; for each of the more than 3N/4 − m values 0 ≤ w ≤ g(N) − m, L_w ≥ m (9.7(a)); an untypical w has I_w atypical of length ≥ m₁, so s_w + 1 ∈ U, injectively; on ℛ = {|U| < N/8} more than 5N/8 − m ≥ N/2 values are typical (N ≥ 8m), and |𝒲| ≥ N/6; the splicing of 9.7(b) gives a competitor path of length n; 9.7(c) gives disjointness; Lemma 9.9(b) gives η^{|𝒲|}. Union bound: at most d(d−1)^{βN}e^{NH(β)} paths ending outside C_β; 2d e^{−c♯N/2} ≤ e^{−βn} since β ≤ c♯/4. ✓
- **Remark 9.12(2)** (flagged item 5): x = (a,a) ∈ C_{1/2}, n = 2a, one turn < κn once a > 1/(2κ); (5) gives 2e^{−c*(2a−1)}; "for a large" is exactly what is needed (Step 1 needs nothing else). The last sentence (whole paths, not straight runs) is accurate. ✓
- **Remark 9.10** (F1) is accurate: the lower tail enters Lemma 9.9 only through ε_K → 0, and E|ω₀| < ∞ is used in Lemma 9.8 (via the last statement of Lemma 2.3) and for the finiteness of Eω₀ and Δ. The example of a single very negative weight at a site common to all members is correct (the sites σ_k, k ∉ J, are common).
- **Remark 9.14** (blind B's route): the stated facts are right (same-type chords are always laminar; distinct heights in 4ℤ differ by ≥ 4; with 9.2(b) and the argument of 9.5(c) the families are disjoint). The decisive step ("a union bound over the antichains of the laminar family …") is only indicated, and the remark ends with "We do not give the details." It is a sketch in substance, but **the word "sketch" does not appear and the remark opens with the unqualified "can also be proved"**; see required fix R2.

### C.4 Remark 7.2 (flagged items 1 and 2) and Sections 4–6 under (M)
- **(a) without a moment assumption: true.** I went through Sections 4–6 line by line. Lemma 4.2 and Claim 4.3 use only the map principle (Lemmas 2.4, 2.5, 2.7) and two atoms; I re-derived Claim 4.3 (excursion analysis: the case j ≤ R+1 by Lemma 2.8(b) and the radius R+2; the case j ≥ R+2 by the window deficit > D₀ against W'_{E₀} ≤ W_{P₀} + D₀; an excursion between two consecutive partners by two disjoint windows against 2D₀). Lemma 5.1 uses (M) (G₁), the chain bound with P(ω₀ > a) small (G₂; possible because s* is not an atom) and P(ω₀ < −K) small (G₃); the discards (1)–(5) and m(b−a) > D₀ are correct. Lemmas 6.1–6.3 use (M) (for β and for β*), the chain bound, P(1−η < ω₀ < 1) → 0, P(ω₀ > 1−η) → p₁ < 1 and P(ω₀ < −K) → 0. I rechecked the counting in 6.1, the map T(ω,π,S_π) ∈ ℰ' and the cost p₁^{−s₀n} in 6.2, and the slab bookkeeping in 6.3 (windows of length R = 2r cover the neighbouring slabs; ≤ 5κm/16 saturated slabs; κn/4 − 7r − 4 ≥ δ₃n good turns). **No step uses Lemma 2.3, Corollary 2.2, Proposition 3.1/3.2 or any integrability**; every purely atomic law is in Case I or Case II. So "(M) ⇒ (T2) for every purely atomic, non-degenerate law" is correct as stated, and so is "no moment assumption is used in this section" (l. 439, 481). Consistency check: by Proposition B(ii) the staircase (d−1 turns) is the unique maximal path with probability e^{−o(n)} when E|ω₀| < ∞ and E e^{tω₀⁺} = ∞ ∀t; so (M) fails for such laws, as it must. **I recommend keeping (a) as stated; restricting it is unnecessary.**
- **(b):** β from (M′), δ' = δ(β) from (T2). Outside the (M′) event, some maximal path of length n ends at x ∈ C_β with ‖x‖ = n−1 and W^{(x)}_max = W^{(n)}_max, so Π^{(x)}_max ⊂ Π^{(n)}_max and |Π^{(x)}_max| ≤ 2^{δn} ≤ 2^{δ'(n−1)} for n ≥ 2 (δ ≤ δ'/2). With at most n^{d−1} sites on level n−1 and the uniformity of (T2) in x, δ = ½min(β, δ') works. ✓
- Theorem 5.2 (δ = ½min(δ₄, ε/4)) and Theorem 6.4 (δ = min(δ₃, δ₄), rate δ/2) are correct under (M), with κ from (M) entering visibly (F3).

### C.5 Theorem C and Theorem 1.1
- **Theorem C** = (H) ⇒ (M), (M′) (Theorems 9.11, 9.13) ⇒ (T2) (Remark 7.2(a)) ⇒ (T1) (Remark 7.2(b)). ✓
- **Theorem 1.1, sufficiency:** E|ω₀| < ∞ gives E ω₀⁻ < ∞, so Theorem C applies. **Necessity:** Proposition B, which I re-derived. (ii) L is the only path through the d−1 corners. On {ω_c > A ∀c}, W_L − W_π > A − A = 0 for every π ≠ L, and A is independent of the corner weights, which gives (4). In the case I < ∞, E A ≤ C₁(n+1) (Corollary 2.2) and Markov; in the case I = ∞, E A ≤ (n+1)^d E|ω₀|. The choices of s_k, c_k, n_k give e^{−o(n_k)}, and δ/2 turns "≥" into the failure of the strict bound in (T2). (i) is the same with one weight at (n−1)e₁. ✓ Theorem 1.1 holds for each of (T1), (T2) separately, as stated.
- **Theorem A** (unchanged): its proof now passes through (M) via Corollary 3.3; the rest of Sections 2–4 and 8 is unchanged from version 1 (git diff), and was verified by both version-1 paper audits; I re-read Lemmas 2.1, 2.3–2.8 and Section 4 in full and found nothing to correct.

**C: PASS.** No mathematical error found in Theorem 1.1, Theorem C, Section 9 or Remark 7.2. One labelling fix (R2) for Remark 9.14.

## D. Own numerical spot checks (`code_audit2_v2/sim_check.py` → `sim_output.txt`; my own dynamic programs, validated against brute force on 200 random boxes: 0 mismatches; evidence only)

**D1. Number of maximal paths, d = 2, x = (n/2, n/2), B = 2000** (Poisson(2): unbounded above with an exponential tail, Case I; `poly15`: P(ω₀ ≥ k) = (k+1)^{−1.5}, integrable without an exponential moment and with I = ∞, the failure mode of Proposition B; `sqrtexp`: P(ω₀ ≥ k) = e^{−√k}):

| law | quantity | n = 20 | 40 | 80 | 160 | 320 |
|---|---|---|---|---|---|---|
| pois2 | P(log₂C ≤ 0.02n) | 0.1845 | 0.0455 | 0.0200 | 0.0005 | 0 |
| | 1% quantile of log₂C/n | 0 | 0 | 0.0125 | 0.0306 | 0.0422 |
| poly15 | P(log₂C ≤ 0.02n) | 0.1340 | 0.0380 | 0.0235 | 0.0060 | 0.0035 |
| | 1% quantile of log₂C/n | 0 | 0 | 0.0125 | 0.0250 | 0.0299 |
| sqrtexp | P(log₂C ≤ 0.02n) | 0.1570 | 0.0380 | 0.0155 | 0 | 0 |

For the Poisson law the frequency of few maximal paths collapses, at a rate compatible with exponential decay, and the 1% quantile grows, as Theorem A/1.1 predicts. For `poly15` the frequency decays only slowly (0.0060 → 0.0035 from n = 160 to 320; P(C = 1) = 0.0005 at n = 160), the direct-sampling signature of the polynomially likely defeating events of Proposition B (case I = ∞). For `sqrtexp` the effect is invisible at these sizes, as §10 says.

**D2. The failure mechanism with the exact threshold** (d = 2; c = (n/2, 0); L the staircase through c, the only path through c; L is the unique maximal path iff ω_c > T := max_{π∌c} W_π − W_{L∖c}, which is independent of ω_c; so P(L unique) = E[F̄(T)], estimated from B = 1000 samples of T with the exact F̄). This is sharper than the paper's bound with A_n (T ≤ A_n):

| law | −ln P(L unique)/n at n = 50 | 100 | 200 | 400 | 800 |
|---|---|---|---|---|---|
| pois2 | 0.793 | 1.525 | 3.302 | 4.238 | 5.604 |
| sqrtexp | 0.180 | 0.177 | 0.138 | 0.101 | 0.074 |
| poly15 | 0.143 | 0.095 | 0.055 | 0.032 | 0.018 |

The rate grows for the Poisson law (P(L unique) decays super-exponentially), and decreases towards 0 for both laws without an exponential moment. This is consistent with Theorem 1.1 and Table 3; my values for `sqrtexp` are below Table 3's, as expected from T ≤ A_n.

**D3. Heavy lower tail in d = 3** (the paper's Table 4 is for d = 2 only): x = (n/3, n/3, n/3), B = 1000, a dynamic program for the minimal number MT of turns of a maximal path (state = last step):

| law | n | mean MT/n | 1% quantile MT/n | min MT/n | 1% quantile log₂C/n |
|---|---|---|---|---|---|
| heavy15 (Table 4's law; E ω₀⁻ < ∞, E(ω₀⁻)² = ∞) | 30 / 60 / 90 | 0.431 / 0.429 / 0.426 | 0.267 / 0.317 / 0.322 | 0.200 / 0.267 / 0.278 | 0.106 / 0.142 / 0.181 |
| pois2 | 30 / 60 / 90 | 0.524 / 0.529 / 0.528 | 0.300 / 0.383 / 0.411 | 0.267 / 0.333 / 0.367 | 0 / 0.017 / 0.022 |

Maximal paths keep a turn density bounded away from 0 (the 1% quantile and the minimum increase with n), and the counts grow exponentially, for the heavy lower tail in d = 3 as in d = 2. This is consistent with Theorems 9.11 and C.

**D: PASS** (all checks consistent with the theorems; no tension with §10).

## E. Consistency with version 1

- **Diff** 724d6d11 → 195c487c: only `main.tex`, `main.pdf`, `STATUS.md`, `code/RUNS.txt` and the three new `code/lower_tail*` files change. `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `REVISIONS.md` and the other scripts and outputs are unchanged. In `main.tex`, Sections 2, 4 and 8, the statements of Theorem A and Proposition B, Tables 1–3 and the bibliography (except the arXiv number of [Nak]) are unchanged (the hunk list has no change inside them); §§5–6 differ only in the hypotheses ((M) instead of the two-sided moment, κ from (M)), with the arguments unchanged.
- **Numbering map:** built version 1 in /tmp (21 pp., md5s of `main.tex`/`main.pdf` as in STATUS) and compared the `.aux` labels: 43 labels keep their numbers; `sec:numerics` 9 → 10, `sec:open` 10 → 11, `rem:reduction` 10.2 → 7.2; `cor:iff` (1.1) and `q:lower` (10.1) are removed; the new labels are exactly those listed in the STATUS map (Theorem 1.1, Theorem C, §9 items, (5), (6), Table 4, Question 11.1). The unlabelled Questions 10.3, 10.4 become 11.2, 11.3. **The map is correct.** The log has no undefined references, so no stale pointer to Corollary 1.1 or Question 10.1 remains.
- **Abstract:** accurate, with one exception. The last sentence dropped the hypothesis E|ω₀| < ∞, which version 1 stated ("Conversely, if E|ω₀| < ∞ but E e^{tω₀⁺} = ∞ …"). It now follows a sentence about laws that "need not be atomic" with only E ω₀⁻ < ∞, so read literally it asserts the failure of (T1)/(T2) for every law without an exponential upper moment, including non-integrable ones. That case is not proved: Remark 8.1(2) says only that it "seems" true. **Required fix R1.** "uses the lower tail only through its integrability" (flagged item 8) is acceptable when read with Remark 9.10: integrability of the lower tail is all that is used.
- **Introduction:** Theorem 1.1 and its two-line proof are correct. "Theorem 1.1 follows from the three results below" is true, though it follows from B and C alone (optional O3). The paragraph "The lower tail" (l. 129) is an accurate outline; its "only through Markov's inequality for the deficits" refers to the family step and is correct there (flagged item 8). (U1) and Remark 3.4's new sentences are correct.
- **Credits (§1.5):** accurate (see B). The Nakajima paragraph is accurate (flagged item 7). The novelty sentence (flagged item 6) is hedged ("As far as we can tell", "We found no …"), and my search found nothing to the contrary.
- **Open questions (§11):** the first sentence correctly says that Question 10.1 of version 1 is answered by Theorem C. Question 11.1 is genuinely open in the paper's framework. The sentence after it is correct: Remark 7.2 reduces Question 11.1 to (M), (M′); a positive answer plus Proposition B without integrability would remove E|ω₀| < ∞ from Theorem 1.1. The list of places where E ω₀⁻ < ∞ is used omits Lemma 9.8, which Remark 9.10 names (optional O4). Question 11.2 is unchanged. In Question 11.3, "Our proofs of (T1) and (T2) use atoms …" is correct, and the new paragraph is correct: ½δ₀ + ½Unif[1,2] satisfies (H), and Theorems 9.11, 9.13 do not use atoms. **No overclaiming in §11.**
- **§10:** the new paragraph and Table 4 are labelled as evidence only and agree with the outputs (A).

**E: PASS WITH FIX R1.**

## F. Name scan

A case-insensitive regular-expression scan (script kept in /tmp, outside the repository) over `main.tex`, the `pdftotext` output of `main.pdf`, the raw and the 89 decompressed streams of `main.pdf`, `STATUS.md`, all of `code/`, this report and `code_audit2_v2/`, for company names, names of assistant software and models (about 25 patterns), generic words for automated assistants, and e-mail patterns: **the only hits are the mandated acknowledgment line** (l. 1005 of `main.tex`; p. 28 of the PDF, one content stream). `STATUS.md` l. 72 refers generically to names of companies and of software tools, without naming any. The raw PDF bytes (metadata included) contain no such name; Creator and Producer are empty, and the `PTEX.Fullbanner` entry is the standard TeX-engine version banner. No e-mail address anywhere. This report and the scratch files contain no such name.

**F: PASS.**

## G. `STATUS.md`, part "Version 2", item by item

| STATUS item | check | result |
|---|---|---|
| Status line "Version 2: awaiting two independent paper audits" | this is audit 2 | ✓ |
| Files: md5s, 1067 lines, 29 pp.; version 1 = 724d6d11 with its md5s, 21 pp.; version-1 audits and `REVISIONS.md` unchanged | `md5sum`, `wc -l`, `pdfinfo`, `git diff --stat` | ✓ all |
| Build: four passes in /tmp, clean log, no auxiliary files in the paper directory; empty Creator/Producer, filled in version 1; author line; title and acknowledgment unchanged; name grep | rebuilt (A); `ls -a`; `pdfinfo` of the version-1 PDF shows both fields filled; diff; own scan (F) | ✓ all |
| Sources and their md5s; constructor B constants | md5sum of the three files; constants compared | ✓ |
| Answer "SOLVED as recorded" and its scope; open items | consistent with Theorem 1.1, Theorem C, §11 and with my re-derivation (C) | ✓ |
| "What changed and where" (preamble … bibliography) | every line reference checked against `main.tex`; hunk list of the version-1 → version-2 diff mapped to sections; the unchanged parts (statements of Theorem A and Proposition B, §§2, 4, 8, Tables 1–3, bibliography except [Nak]) confirmed; §§5–6 hunks are only the hypothesis swaps | ✓, with two slips **in STATUS (not in the paper)**: the macros are at l. 30–38, not "24–32"; and the abstract item omits that the version-1 sentence "Hence polynomial moment assumptions do not suffice if the exponential rate is kept." was also removed and that E\|ω₀\| < ∞ was moved out of the "Conversely" sentence (see R1) |
| Numbering map | `.aux` label comparison (E) | ✓ exact |
| New results table: sources and statuses | re-derived independently (C); machine check of 9.2–9.7 (`chords_check.py`) | ✓; I confirm Remark 7.2(a) **without** a moment assumption as well |
| Credits | §1.5 vs version 1 and the record | ✓ |
| F1–F5 applied | F1 l. 780–782 ("beyond the integrability", "does not improve with L", the common-site reason); F2 l. 815; F3 (§§5–6 under (M), κ visible in 5.2 and 6.4); F4 l. 825 ("for $a$ large"); F5 last sentence of Remark 9.12(2) | ✓ all five present |
| Flagged 1: Remark 7.2(a) without a moment assumption; "no moment assumption is used" (l. 439, 481) | C.4 | **true; keep as stated** |
| Flagged 2: Remark 7.2(b) with δ = ½min(β, δ′) | C.4 | ✓ correct |
| Flagged 3: §9 write-up (9.5(c) mixed case, 9.7, union bound in 9.8, conditioning in 9.11 Step 1(iv), 9.13 Step 1) | C.1–C.3 | ✓ all five correct |
| Flagged 4: Remark 9.14 is a sketch | C.3 | content fine, but not labelled as a sketch → **R2** |
| Flagged 5: Remark 9.12(2) and "for a large"; §10 says only "a much smaller κ" (l. 979) | C.3 | ✓ |
| Flagged 6: description of the first version (l. 129, 147, 985) and novelty sentence (l. 151) | B, E | ✓ accurate and hedged |
| Flagged 7: Nakajima paragraph (l. 149) | read [Nak] Definition 1 and Theorem 1 in the arXiv source | ✓ accurate |
| Flagged 8: "only through its integrability" / "only through Markov's inequality for the deficits" | E | ✓ acceptable as written (optional O4 for §11) |
| Flagged 9: Question 11.1, the sentence after it, the paragraph after Question 11.3 | E | ✓ no overclaiming |
| Flagged 10: "Heavy lower tails", Table 4, `lower_tail.py` | A (byte-identical rerun, 60/60 entries), D3 (own d = 3 check) | ✓ evidence only, labelled as such |
| References: eleven items, [Nak] arXiv number added, [DKNPS, Proposition 3] in the footnote list | B | ✓ |
| Reproducibility: `lower_tail.py` description, validation, Table 4, laws (P(k ≥ j) = j^{−α}, values 1/0 with probability 0.45 each, −k with probability 0.1), the n = 400 figures (0.305/0.306/0.287; 0.255/0.255/0.2375; 0.147/0.145/0.175), `RUNS.txt` | read `lower_tail.py` (`sample`, `validate`); output file | ✓ all |

**G: PASS** (two minor slips in STATUS itself, listed above for the coordinator; they need no change to the paper).

## H. Required fixes and optional suggestions

### Required fixes (2)

**R1. Abstract, last sentence (`main.tex` l. 58): restore the integrability hypothesis.** Proposition B assumes E|ω₀| < ∞, and Remark 8.1(2) says explicitly that the non-integrable case is not claimed ("It seems that Proposition B remains true without it … We do not claim this here."). The sentence follows one about laws that "need not be atomic" with only E ω₀⁻ < ∞, so as written it claims the failure of (T1) and (T2) for every law without an exponential moment of ω₀⁺, integrable or not. Version 1 had the hypothesis.
- Old: `Conversely, if $\E e^{t\omega_0^+}=\infty$ for every $t>0$, a few large weights`
- New: `Conversely, if $\E|\omega_0|<\infty$ and $\E e^{t\omega_0^+}=\infty$ for every $t>0$, a few large weights`

**R2. Remark 9.14 (`main.tex` l. 856–858): label the sketch as a sketch.** The remark asserts "can also be proved", while its decisive step (the union bound over antichains of the laminar family) is only indicated. The phrases "along the following lines" and "We do not give the details" make this implicit, but the word "sketch" does not appear.
- Old (l. 856): `\begin{remark}[a variant]\label{rem:variant}`
- New: `\begin{remark}[a variant; sketch]\label{rem:variant}`
- Old (end of l. 857): `We do not give the details.`
- New: `This is only a sketch; we do not give the details, and nothing else in the paper depends on this remark.`

Neither fix changes a statement, a proof, the numbering or the page count materially.

### Optional suggestions
- **O1.** Remark 7.2 carries a full proof that Theorem C relies on; consider making it "Proposition 7.2" (the number stays 7.2, since the counters are shared).
- **O2.** A one-line remark after Theorem 9.13 (or in Remark 9.12): for non-degenerate laws with E|ω₀| < ∞, Proposition B shows that (M) and (M′) **fail** when E e^{tω₀⁺} = ∞ for all t (the staircase has d−1 turns; the straight path ends outside every cone C_β). So, for integrable laws, (M) ⇔ (M′) ⇔ E e^{tω₀⁺} < ∞ for some t, which shows that Theorems 9.11 and 9.13 are sharp in the upper tail.
- **O3.** l. 92: "Theorem~\ref{thm:main} follows from the three results below." could read "Theorem~\ref{thm:main} follows from Theorem~\ref{thm:C} and Proposition~\ref{prop:B} below; Theorem~\ref{thm:A}, the special case of Theorem~\ref{thm:C} with two-sided exponential moments, is proved first." The current text is true but less precise.
- **O4.** l. 991: "use $\E\omega_0^-<\infty$ in Lemma~\ref{lem:family}, and through the finiteness of $\E\omega_0$ and $\Delta$" could add "in Lemma~\ref{lem:sparse} (through the last statement of Lemma~\ref{lem:chernoff})", matching Remark 9.10.
- **O5.** Optional citations: Hambly–Martin, *Heavy tails in last-passage percolation*, PTRF 137 (2007), 227–275, at "In last passage, large weights attract maximal paths" (l. 149); Fukushima–Junk, PTRF 183 (2022), 1119–1151, next to [GGM, Lac].
- **O6.** The abstract could keep version 1's informative consequence "Hence polynomial moment assumptions do not suffice if the exponential rate is kept." (true by Proposition B; its removal loses nothing essential).
- **O7.** For STATUS (not the paper): the preamble line range "24–32" should be "30–38", and the abstract item could mention the two further changes noted in G.

## Verdict

**PASS WITH FIXES** — 2 required fixes (R1: the abstract's converse sentence must restore E|ω₀| < ∞; R2: Remark 9.14 must be labelled as a sketch). Both are wording fixes. My independent re-derivation found no mathematical error in Theorem 1.1, Theorem C, Section 9 (Lemmas 9.2–9.9, Theorems 9.11 and 9.13), Remark 7.2 (including (a) without a moment assumption) or Sections 4–6 under (M). The build, the metadata and all code reproduce exactly, and the literature and credit statements are accurate.

## Confirmation round (version 2, revision 1)

- **Revision checked:** commit 16c542bf (HEAD). **md5 checked:** `main.tex` 39ba4b9f73f7f3e5a964c354cc27fd31 (matches; 1068 lines), `main.pdf` 8fff42deae9971d8d78b3a49327c06d4 (matches; 29 pp.). I read `REVISIONS.md`, part "Version 2, revision 1", and the word diff of `main.tex` from 195c487c to 16c542bf (six hunks; the PDF was not diffed). `code/` is unchanged. I did not read the other audit beyond what `REVISIONS.md` quotes.

**(1) Required fixes: both applied verbatim.**
- **R1** (new l. 59, abstract, p. 1): "Conversely, if $\E|\omega_0|<\infty$ and $\E e^{t\omega_0^+}=\infty$ for every $t>0$, …". This is exactly my text, and the sentence now has the hypotheses of Proposition B. ✓
- **R2** (new l. 857–858, p. 25): the title is `[a variant; sketch]`, and the last sentence reads "This is only a sketch; we do not give the details, and nothing else in the paper depends on this remark." This is exactly my text. The added claim is true: `rem:variant` is never referenced. ✓

**(2) Every other change is correct, with no error or overclaim.**
- **New l. 93 (my O3, reworded):** "Theorem~\ref{thm:main} follows from the second and the third of the three results below, Proposition~\ref{prop:B} and Theorem~\ref{thm:C}." This is correct. The text that follows introduces Theorem A ("The first one"), Proposition B ("The second result") and Theorem C ("The third result"), and the proof of Theorem 1.1 uses exactly Theorem C and Proposition B. New l. 128 already says that Theorem A is the special case of Theorem C and is proved first. The deviation from my wording keeps these references intact and is preferable. ✓
- **New l. 130 (other audit, suggestion 2):** "and, beyond the finiteness of $\E\omega_0$ and $\Delta$, this uses the lower tail only through Markov's inequality for the deficits". This is accurate. It matches the proof of Lemma 9.9 (E ω̃₀ ≥ E ω₀, Δ̃_K ≥ Δ/2, τ = Δ/24, Markov for Σ D_z) and Remark 9.10. ✓
- **New l. 858, "chords of one type" (other audit, suggestion 1, second half):** this is correct, and it is needed for the laminar-family step of the sketch. I verified the crossing example: on the profile 0,1,2,3,4,3,2,1,0,1,2,3,4, the lower chord (0,8) at height 0 and the upper chord (4,12) at height 4 have crossing sets of inner indices. Blind reconstruction B (md5 ff77526dfa86cc8a9a6834b790fb82af, §3.1 and §8) uses long complete excursions of one type at heights in 4ℤ, whose portions form a laminar family. So the remark records that route accurately, consistently with its second sentence. ✓
- **New l. 992 (my O4):** this is my text, and it now matches Remark 9.10. ✓
- **New l. 10** (`\ifdefined\pdfsuppressptexinfo\pdfsuppressptexinfo=-1\fi`): this is the standard pdfTeX switch. It removes every `PTEX` key and changes nothing else (see the build below). ✓
- **`STATUS.md` (my O7):** the preamble range now reads 30–38, and the abstract item records both further changes. ✓ One minor STATUS remark, not about the paper: l. 66–67 still say that `REVISIONS.md` is "unchanged and refer[s] to version 1". It now has an appended part "Version 2, revision 1", whose header says that everything above it is the unchanged version-1 record. The coordinator may want to adjust that sentence.
- O1, O2, O5 and O6 were not adopted. The reasons in `REVISIONS.md` are acceptable, since all four were optional.

**(3) Build, metadata and code.**
- **Fresh build** (`main.tex` alone in `/tmp/audit2v2r1_build/`; four `pdflatex -interaction=nonstopmode -halt-on-error` passes at `nice -n 10` on two cores): all passes exit 0. The log has no warning, no undefined reference or citation, no over/underfull box and no rerun request. The `.aux` file is identical after passes 2, 3 and 4, and the terminal outputs of passes 3 and 4 are identical. The fresh PDF (525980 bytes) is **byte-identical to the committed `main.pdf` after normalising `/CreationDate`, `/ModDate` and `/ID`**; the raw files differ in 66 bytes, all in those fields.
- **pdfinfo:** **29 pages**, Title = the paper's title, Author "Curated by Paata Ivanisvili", Creator and Producer empty, "Custom Metadata: no", no metadata stream. There is no `PTEX` key in either the fresh or the committed PDF.
- **Numbering:** all 74 labels keep their numbers and pages (e.g. Remark 7.2 on p. 17, Remark 9.14 on p. 25, Question 11.1 and Table 4 on p. 28).
- **Author line and acknowledgment:** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` renders as "Curated by Paata Ivanisvili". The acknowledgment (new l. 1004–1006, p. 28) is the single mandated line.
- **Name scan:** I scanned `main.tex`, the PDF text, the raw PDF and its 89 decompressed streams, `STATUS.md`, `REVISIONS.md`, `code/`, this report and `code_audit2_v2/`. Software tools are named only in the acknowledgment line. There is no company name, and no e-mail address appears in any text source or in the PDF text.
- **Precision to my §F above:** the claim "No e-mail address anywhere" should be read as "in the text sources and the PDF text". The PDF file itself contains, inside one embedded third-party font program, that font's copyright notice with its designer's e-mail address. This font program is identical in version 1, version 2 and revision 1, as `REVISIONS.md` notes. It is not text of the paper and not an address of the authors.
- **Code rerun** (copies of `code/*.py` in `/tmp/audit2v2r1_code/`, `taskset -c 0,1`, `nice -n 10`, `timeout 600`, no byte-code; the commands of `code/RUNS.txt`):

| command | runtime | result |
|---|---|---|
| `lower_tail.py validate` | < 1 s | byte-identical to `lower_tail_validate.txt` |
| `lower_tail.py heavy15,heavy11,bern 50,100,200,400 4000 2027` | 48 s | byte-identical to `lower_tail_output.txt` (Table 4) |
| `count_paths.py validate` | < 1 s | byte-identical to `validate_output.txt` |
| `propB_mechanism.py` | 5 s | byte-identical to `propB_output.txt` (Table 3) |
| `count_paths.py bern,…,poly3 50,100,200,400 4000 2026` | 85 s | byte-identical to `counts_output.txt` (Table 1) |
| `surgery_check.py` none/nog3/sep2/boxR (seed 2026) | 202 s in total | byte-identical to `surgery_output.txt` (Table 2) |

**Verdict (confirmation round): PASS.** R1 and R2 are applied verbatim, and the other five edits (four in `main.tex`, plus O7 in `STATUS.md`) are correct and claim nothing beyond what is proved. The build is clean (29 pp., metadata, author line and acknowledgment as required), and all of `code/` reproduces byte for byte. No problem remains in the paper.
