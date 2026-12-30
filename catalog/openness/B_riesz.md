# Openness check B: Riesz transforms, nonhomogeneous CZ theory, Favard length, two-weight Hilbert transform

Scope: 37 candidate IDs from P030, P049, P052, P053, P069, P075, P082, P083, P085, P086, P091, P092, P094, P097, P104, P108, P110, P111, P118.
All searches and checks were run on 2026-12-06. Twins are grouped in one block, with a per-ID note on how each formulation differs.

## Summary

| Status | Count | IDs |
|---|---|---|
| SOLVED | 13 | P049-Q1 (codimension one, the setting of the source; moved from PARTIALLY SOLVED on 2026-12-22), P082-Q1 and P110-Q1 (preprint; moved from UNCLEAR on 2026-12-21), P052-Q3 (preprint; moved from UNCLEAR on 2026-12-21), P052-Q1 (preprint; moved from UNCLEAR on 2026-12-22), P030-Q1 (negative), P052-Q2 (negative), P069-Q1 (negative), P069-Q2, P069-Q3 (preprint; moved from UNCLEAR in the re-check of 2026-12-20), P083-Q2 (immediate corollary of JNRT), P097-Q1 (as stated, for \(s\in(d-1,d)\)), P108-Q3 |
| PARTIALLY SOLVED | 6 | P053-Q1, P083-Q1, P104-Q2, P085-Q1, P092-Q2, P104-Q1 |
| STILL OPEN | 17 | P030-Q2, P108-Q1, P110-Q2, P111-Q1, P075-Q1, P092-Q1, P086-Q1, P091-Q1, P082-Q2, P083-Q3, P118-Q1, P111-Q2, P104-Q3, P097-Q2, P094-Q1, P108-Q2, P110-Q4 |
| UNCLEAR | 1 | P110-Q3 (methodological question) |

Labelling note. Three entries (P052-Q3, P082-Q1, P110-Q1) rest on proofs that are unrefereed but formally verified in Lean 4/Mathlib.
I checked that each formal statement matches the catalogue problem. I also rebuilt the P052-Q3 proof locally and printed its axioms.
Under the status policy for unrefereed claims (catalog/INSTRUCTIONS_openness.md) they were UNCLEAR; nobody should spend effort attacking them in any case. (2026-12-21: P082-Q1 and P110-Q1 are now SOLVED (preprint), because two readers of this project checked the human-readable proof; P052-Q3 is SOLVED (preprint) by another paper. See the last lines of the blocks.)

New findings that change catalogue assessments:
- David–Semmes in codimension > 1 is claimed solved in an unrefereed 2026 preprint (Sept/Oct 2026), with the main theorem formalized in Lean. (2026-12-21: proof checked twice, SOLVED (preprint).)
- \(\mathrm{Fav}(\mathcal K_n)\le Cn^{-156307/625000}\) (\(>1/4\)) is machine-checked (Sept 2026).
- A direct proof of \(A_2\Rightarrow\) Helson–Szegő is claimed (arXiv:2610.32922, Oct 2026).
- P108-Q3 was already answered by P110 (JNT 2018).
- P083-Q2 follows in a few lines from JNRT's quantitative theorem.

## Shared search log (2026-12-06)

Tools: OpenAlex API (citing works, full-text phrase search), arXiv API, zbMATH Open API, WebSearch (several phrasings per topic, including `site:mathoverflow.net`), WebFetch, a public code repository.
arXiv sources downloaded and grepped:
1810.13299, 2106.00303, 2112.00540, 2210.09522, 1803.02854, 1607.07663, 2509.02882, 2509.26547, 2510.26934, 2512.14534, 2607.16457, 2609.32179, 2610.15981, 2610.35502, 2610.42142, and the unrefereed 2026 preprint PDF.
Local sources in `/workspace/data/src` (P110, P111) were also grepped.

- OpenAlex citing works. Titles were scanned and relevant abstracts or full texts opened; P030 titles were only keyword-filtered.
  - P030 368, P049 3, P052 42, P053 23, P069 89, P075 37, P082 148, P083 10, P085 22, P086 61.
  - P091 8, P092 2, P094 16, P097 11 (+4 for arXiv 1409.8556), P104 15, P108 1, P110 9, P111 14.
  - P118 0 (both journal and arXiv versions).
- OpenAlex full-text phrase search (hits):
  - "Mateu-Prat-Verdera conjecture" 2 (both 2018); "maximum principle for the Riesz transform" 3 (2013–2018).
  - "reflectionless measures" 50 (the only Riesz-relevant 2026 hit is Chen–Liu–Liu); "David-Semmes problem" 24.
  - "four-corner Cantor set" 103; "Helson-Szegő condition" 18; "Riesz transform of codimension smaller than one" 9.
  - "homogeneous Calderón-Zygmund operators" 41 (none relevant); "weak boundedness property" 189 (first 100 titles scanned, none relevant).
  - "local Tb theorem" 65; "pivotal condition" 544 (noise).
  - "unbuffered", "symmetric measure", "Huovinen", "Wolff energy" and "Jones energy" gave 23064, 9459, 16969, 173 and 3107 hits (noise, unusable).
- arXiv API (hits):
  - `ti:"principal value" AND abs:"non-homogeneous"` 0; `abs:"principal values" AND abs:"Calderon-Zygmund" AND abs:measure` 0.
  - `abs:"principal value" AND abs:"singular integral" AND abs:"odd kernel"` 1; `au:Jaye AND au:Merchan` 3; `au:Mateu AND au:Prat` 11; `au:Chunaev` 17.
  - `abs:"purely unrectifiable" AND abs:"singular integral"` 3; `all:"Riesz transform" AND all:"non-integer"` 5; `abs:"Riesz transform" AND abs:"non-integer"` 2.
  - `abs:"Wolff energy" AND abs:Riesz` 3; `abs:reflectionless AND abs:Riesz` 4; `abs:"maximum principle" AND abs:"Riesz transform"` 2; `abs:"s-Riesz transform"` 4.
  - `all:"David-Semmes" AND abs:Riesz` 3; `abs:"Riesz transform" AND abs:codimension` 4; `abs:"Riesz transforms" AND abs:"maximum principle"` 2; `abs:"Riesz transform" AND abs:Cantor` 2.
  - `abs:Riesz AND abs:"non-integer dimension"` 4; `abs:"Riesz transform" AND abs:"fractional dimension"` 1; `abs:Riesz AND abs:"Wolff potential"` 7.
  - `au:Chunaev AND abs:rectifiability` 3; `ti:"Even singular integral operators"` 3; `ti:"Huovinen transform"` 1.
- zbMATH Open (hits):
  - "reflectionless Riesz" 9; "Riesz transform reflectionless" 7; "Riesz transform Wolff energy" 2; "Mateu Prat Verdera" 4; "non-integer Riesz transform" 7.
  - "Favard length four corner Cantor" 10; "maximum principle Riesz transform" 13 (only Eiderman–Nazarov relevant); "Riesz transform uniform rectifiability codimension" 5.
  - "two weight Hilbert transform" 161; "local Tb theorem" 56; "symmetric measures Mattila" 6; "principal values Calderon-Zygmund nonhomogeneous" 1.
  - "Helson-Szego A2" 2 (includes arXiv:2610.32922); "purely unrectifiable singular integral bounded" 9; "BAUPP BWGL" 1 (Tolsa arXiv:2509.26547).
  - "Improved Power Laws Favard Length" 1 (still a preprint record).
- WebSearch, 5 results per query:
  - "s-Riesz transform unbounded s-dimensional measure non-integer 1<s<d-1 open problem 2024 2025 2026 Eiderman Nazarov Volberg extension"
  - "reflectionless measure s-Riesz transform growth at infinity mu(B(0,R)) R^{s/2} lower bound Jaye Nazarov"
  - "homogeneous odd Calderon-Zygmund kernels Omega(x/|x|)/|x|^s bounded L2(mu) implies Wolff energy non-integer s Jaye Nazarov"
  - "phi-symmetric measures classification Mattila Preiss symmetric measures R^n discrete symmetric measures open problem"
  - "mathoverflow Riesz transform uniform rectifiability David-Semmes problem higher codimension"
  - `site:mathoverflow.net Riesz transform rectifiability OR "Favard length" OR "reflectionless" OR "Wolff energy"` (no relevant thread)
  - "classification reflectionless measures s-Riesz transform d-1<s<d periodic parallel hyperplanes Lebesgue measure restricted growth"
  - Earlier phrasings covered: Favard length / four-corner Cantor set records and Lean formalizations; the unrefereed 2026 David–Semmes preprint; A2 / Helson–Szegő direct proof; the unbuffered local Tb theorem; principal values of CZOs; weak-boundedness variants.
- MathOverflow / math.SE: no thread on any of these problems. One 2025 MO thread ("Convolution with a weakly singular kernel", comments by fedja) is tangential.
- Surveys and ICM:
  - Tolsa, ICM 2026, arXiv:2607.16457.
  - Tolsa, SIAM survey 2026, doi 10.1137/25m1804054.
  - Dąbrowski, "Survey on Favard length and rectifiability", arXiv:2610.35502.
  - Mattila, "Rectifiability: a survey", arXiv:2112.00540 (LMS Lecture Note Ser. 483, CUP 2023).

---

### P030-Q1: Principal values for general CZOs on nonhomogeneous spaces
- Statement: if \(\mu(B(x,r))\le r^d\) on \(\mathbb R^N\) and a \(d\)-dimensional CZ kernel has uniformly \(L^2(\mu)\)-bounded truncations, must \(\lim_{\varepsilon\to0}T_\varepsilon f\) exist \(\mu\)-a.e. for every \(f\in L^2(\mu)\)? Variants ask the same for odd or convolution kernels.
- Status: SOLVED (negative, even for an odd smooth convolution kernel in \(\mathbb C\)).
- Evidence:
  - Jaye–Nazarov, "Three revolutions in the kernel are worse than one", IMRN 2018, doi 10.1093/imrn/rnx101, arXiv:1307.3678 (= P094), Thm 1.1 and §8. For \(K(z)=\bar z/z^2\) there is a purely unrectifiable probability measure with \(\mu(B(z,r))\le Cr\) and \(\mathcal H^1(\operatorname{supp}\mu)<\infty\). Its \(T_\mu\) is bounded on \(L^2(\mu)\), yet \(T_\mu(1)\) fails to exist as a principal value \(\mu\)-a.e.
  - Analogues:
    - Mateu–Prat, Ann. Fenn. Math. 46 (2021), doi 10.5186/aasfm.2021.4613: codimension 1 in \(\mathbb R^d\).
    - Jaye–Vempati, PAMS 2024, doi 10.1090/proc/16994, arXiv:2210.09522: even kernels in codimension 2, with PV failing a.e.
- Most recent confirmation of openness: not applicable as posed. The natural remnant is the \(m\)-Riesz kernel with \(1<m<d-1\) and general measures.
  - Mattila (arXiv:2112.00540, CUP 2023): "But we only know this going through rectifiability. It would be interesting to have a direct proof, or any proof when \(1<m<n-1\)."
  - The unrefereed 2026 preprint (§8; see P082-Q1) claims PV existence only for AD-regular \(\mu\).
- Best known results now:
  - Positive results: the Cauchy kernel for general measures (Tolsa, J. Reine Angew. Math. 1998), and the \(m\)-Riesz kernels with \(m=1\) or \(m=d-1\) for \(\mu=\mathcal H^m|_E\), \(\mathcal H^m(E)<\infty\) (via rectifiability).
  - Converse direction, for all \(n\): PV existence implies rectifiability (Tolsa, JFA; restated in Tolsa ICM 2026).
- Searches done: OpenAlex citing P030 (368, titles keyword-filtered); arXiv `ti:"principal value" AND abs:"non-homogeneous"` (0), `abs:"principal values" AND abs:"Calderon-Zygmund" AND abs:measure` (0), `abs:"principal value" AND abs:"singular integral" AND abs:"odd kernel"` (1), `au:Jaye AND au:Merchan` (3); zbMATH "principal values Calderon-Zygmund nonhomogeneous" (1), "purely unrectifiable singular integral bounded" (9); WebSearch (principal values / CZO / non-homogeneous / counterexample); 2026-12-06.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=n/a (closed); key difficulty=the Riesz remnant is as hard as rectifiability in codimension > 1; suggested angle=none.

### P030-Q2: Mutual (non-)implications between four weak-boundedness conditions
- Statement: for CZ kernels and measures with \(\mu(B(x,r))\le r^d\), decide all implications and non-implications among four conditions. (W1) is \(|\langle T\chi_Q,\chi_Q\rangle|\le C\mu(AQ)\); (W2) is the dilated cross version with \(\chi_{aQ},\chi_Q\); (W3) and (W4) are the analogues with balls.
- Status: STILL OPEN (low confidence and low interest: no later paper addresses it).
- Evidence: later nonhomogeneous T1/Tb theory (NTV, Tolsa's monograph) fixes one weak-boundedness formulation; no comparison of these four variants was located. The source itself says no counterexamples were constructed.
- Most recent confirmation of openness: none beyond the source paper (NTV, "The Tb-theorem on non-homogeneous spaces", Acta Math. 190 (2003), no. 2, 151–239, DOI 10.1007/BF02392690, §0.3.3, p. 167); no 2023–2026 paper mentions the question.
- Best known results now: none specific.
- Searches done: OpenAlex citing P030 (368, titles keyword-filtered for "weak boundedness"); OpenAlex full text "weak boundedness property" (189, first 100 titles scanned, nothing relevant); WebSearch "weak boundedness property cubes balls non-doubling measure counterexample Calderón–Zygmund" (nothing relevant); 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=little interest, and possibly folklore; suggested angle=build non-doubling measures concentrated near cube faces versus spheres to separate the cube and ball conditions.

### P049-Q1: Multidimensional curvature-type criterion for \(L^2\)-boundedness of Riesz transforms
- Statement: find a geometric criterion characterizing the measures with \(\mu(B(x,r))\le Cr^{m}\) whose \(m\)-dimensional Riesz transform is \(L^2(\mu)\)-bounded, for \(m=n-1\) in \(\mathbb R^n\) and more generally \(1<m<n\). This would be the analogue of the Melnikov–Verdera/Tolsa curvature condition.
- Status: SOLVED in codimension one, the setting of the source, since 2026-12-22; see the last line of this block. Earlier: PARTIALLY SOLVED.
- Evidence:
  - Codimension 1 is solved. For \(\mu(B(x,r))\le r^{n-1}\), \(\|R_\mu\|^2+\|\mu\|\approx\int_0^\infty\!\!\int\beta^{n-1,2}_\mu(x,r)^2\frac{\mu(B(x,r))}{r^{n-1}}\,d\mu\,\frac{dr}{r}+\|\mu\|\).
    - The \(\lesssim\) direction is Girela-Sarrión (arXiv:1505.07264; J. Anal. Math. 2019), for all \(m\) and all odd kernels.
    - The \(\gtrsim\) direction is Dąbrowski–Tolsa (arXiv:2106.00303) plus Tolsa (arXiv:2106.00680); the two proofs are merged in Dąbrowski–Tolsa, arXiv:2402.08615, published as Mem. AMS 321 (2026), no. 1634, doi 10.1090/memo/1634.
  - For all \(m\), \(L^2\)-boundedness of all radial-type (Mattila–Preiss) kernels implies the right-hand side is finite: Jaye–Nazarov–Tolsa, Adv. Math. 339 (2018), arXiv:1612.04754.
  - For AD-regular \(\mu\) with \(2\le m\le n-2\), \(\gtrsim\) would follow from the unrefereed 2026 claim (P082-Q1).
- Most recent confirmation of openness: Mattila (arXiv:2112.00540, CUP 2023): "The validity of \('\gtrsim'\) in Theorem DT21 for \(1<m<n-1\) is an open question, as it should be, since the David-Semmes conjecture is then open." The unrefereed 2026 preprint covers only AD-regular measures; I found no general-measure result through 2026-12-06.
- Best known results now: a full characterization for \(m=1\) (curvature) and \(m=n-1\) (Dąbrowski–Tolsa); only \(\lesssim\) for \(1<m<n-1\).
- Searches done: OpenAlex citing P049 (3); arXiv `abs:"Wolff energy" AND abs:Riesz` (3); zbMATH "Riesz transform Wolff energy" (2); WebSearch on Riesz transform / β-numbers / general measures characterization; Mattila survey grep; 2026-12-06.
- Attack assessment: precision=semi (the form of the criterion is not prescribed); tractability=low; key difficulty=it contains the non-AD-regular David–Semmes problem and the ENV lower-density step in codimension > 1; suggested angle=none.
- 2026-12-21: status unchanged (PARTIALLY SOLVED). For AD-regular \(\mu\) the criterion now holds for every \(m\), by the solution of P082-Q1 (preprint) and David–Semmes 1991 with Jaye–Nazarov–Tolsa 2018, Theorem 1.3. Open: necessity for \(1<m<n-1\) and measures that are not AD-regular.
- 2026-12-22, 00:09 PT: literature status unchanged. **Result of this project** (hostile audit, blind reconstruction, third reading; `targets/riesz-square-function/AUDIT.md`): the Jones energy criterion, and a criterion of Menger curvature type, hold for all \(1<m<n\) if \(n\le11\); for \(n\ge12\) if \(\min(m,n-m)\le3\), if \(\min(m,n-m)=4\) and \(n\le15\), and if \(\min(m,n-m)=5\) and \(n=12\). Open: the necessity for the other pairs (first one \(m=6\), \(n=12\)), measures that are not AD-regular.
- 2026-12-22, 04:38 PT: literature status unchanged (PARTIALLY SOLVED). **Larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`): both criteria hold for all \(1<m<n\) if \(n\le52\), and in every dimension for \(m\le13\) and for \(n-m\le3\) (and for some further pairs). Open: the necessity for \(n\ge53\), \(m\ge14\), \(n-m\ge4\) (some of these pairs are also settled; the first open one is \(m=20\), \(n=53\)), measures that are not AD-regular. The method (positive semi-definite three-point kernels) cannot cover all of them: for \(m\ge62\), \(n-m\ge36\) and for \(m\ge32\), \(n-m\ge60\) only the trivial decomposition exists; this is no evidence against the statement.
- 2026-12-22, 06:50 PT: literature status unchanged (PARTIALLY SOLVED). **Larger range by this project** (hostile audit and blind reconstruction VALID; `targets/square-function-sio-direct/AUDIT.md`, Part 3): a duality \(m\leftrightarrow n-m\) by the Fourier transform gives both criteria for all \(1<m<n\) if \(n\le53\), and in every dimension for \(m\le13\) and for \(n-m\le13\) (and for some further pairs). Open: the necessity for \(n\ge54\), \(m\ge14\), \(n-m\ge14\) (some of these pairs are also settled; the first open ones are \(n=54\), \(20\le m\le34\)), measures that are not AD-regular. Limits of three-point arguments (`targets/riesz-forms-higher-degree/AUDIT.md`): see the last line of P053-Q1.
- 2026-12-22, 07:30 PT: **SOLVED in codimension one, the setting of the source** (refereed): D. Dąbrowski, X. Tolsa, Mem. Amer. Math. Soc. 321 (2026), no. 1634 (arXiv:2402.08615v2; with X. Tolsa, arXiv:2106.00680), Theorem 1.2: for \(\mu\) without point masses the \((n-1)\)-dimensional Riesz transform in \(\mathbb R^n\) is bounded on \(L^2(\mu)\) if and only if \(\mu\) has growth of degree \(n-1\) and the energy of its \(\beta\)-numbers on every ball is at most a multiple of the mass; sufficiency Girela-Sarrión 2019. Label changed after a unanimous vote of three readers (`catalog/recheck/panel_1.md`, `panel_2.md`, `panel_3.md`). *Confirmation of the setting:* the only criterion in several dimensions in the source is Theorem 6.2, for the \((n-1)\)-dimensional Riesz transform (§6, item 4: "Let us be in \(\mathbb R^n\) now. Let \(E\) be a compact subset of \(\mathbb R^n\) such that \(0<\mathcal H^{n-1}(E)<\infty\)"); items 2) and 3) of §6 are about the plane; the two preprints of 1999 have no remark on several dimensions. The first lines of §6 (item 1, Theorem 6.1) were not accessible; the text applies Theorem 6.1 only in the plane. *Extension, not in the source:* \(1<m<n-1\), proved by this project for \(n\le53\) and for \(\min(m,n-m)\le13\) (see the line above), open for \(n\ge54\), \(m\ge14\), \(n-m\ge14\) (some of these pairs are also settled), and there only for measures that are not AD-regular.
- 2026-12-22, 09:29 PT: literature status unchanged (SOLVED in codimension one). **Extension, larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`, Part 2): for \(1<m<n-1\) both criteria hold if \(n\le59\), and in every dimension for \(m\le14\) and for \(n-m\le14\) (and for some further pairs). Open: the necessity for \(n\ge60\), \(m\ge15\), \(n-m\ge15\) (some of these pairs are also settled; the first open ones are \(n=60\), \(m=18,20,\dots,42\)), measures that are not AD-regular.

### P052-Q1: Exact rate of decay of \(\mathrm{Fav}(\mathcal K_n)\)
- Statement: determine \(\phi(n)\) with \(\mathrm{Fav}(\mathcal K_n)\asymp\phi(n)\) for the four-corner Cantor approximants \(\mathcal K_n=\mathcal C_n\times\mathcal C_n\).
- Status: SOLVED (preprint), since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), before that STILL OPEN.
- Evidence:
  - Lower bound: \(\mathrm{Fav}(\mathcal K_n)\gtrsim\log n/n\), Bateman–Volberg, Math. Res. Lett. 17 (2010) 959–967, doi 10.4310/MRL.2010.v17.n5.a12.
  - Refereed upper bound: \(C_\delta n^{-1/6+\delta}\), Nazarov–Peres–Volberg, St. Petersburg Math. J. 22 (2011), arXiv:0801.2942.
  - Unrefereed upper bounds:
    - Marshall, arXiv:2509.02882 (latest version, 2026): \(N^{-1/5+u}\) for every \(u>0\). An earlier version claimed \(1/4\), now withdrawn. The author writes: "Anything beyond this \(1/5\) barrier would require either a significant reworking of the combinatorial arguments … or else another perspective".
    - Lean-verified \(Cn^{-156307/625000}=Cn^{-0.2500912}\) (see P052-Q3).
  - Claimed solution (why UNCLEAR): Y. Peng, H. Tang, Z. Zheng, "The exact asymptotic for the Favard length of the four-corner Cantor set", Hexagon preprint 2612.01998v2 (Dec 14, 2026), https://hexagonmath.org/2612.01998v2, Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\sim\mathcal C\log n/n\) and \(c\log n/n\le\mathrm{Fav}(\mathcal K_n)\le B\log n/n\). The record declares a mix of human-written and AI-generated text (AI tools used for derivations, certificates and a Lean 4 formalization whose clean build is not yet verified); unrefereed, not independently checked. Not counted as solved under the policy for AI-assisted claims.
- Most recent confirmation of openness (before the Dec 2026 claim):
  - Dąbrowski, "Survey on Favard length and rectifiability", arXiv:2610.35502 (Oct 2026): "What is the rate of decay of \(\mathrm{Fav}(K_n)\)? … improved in a very recent preprint of Marshall to \(\mathrm{Fav}(K_n)\lesssim_\varepsilon n^{-(1/5-\varepsilon)}\)". On \(\log n/n\): "currently this is the best lower bound for \(\mathrm{Fav}(K_n)\)".
  - Łaba–McDonald–Taylor, arXiv:2607.28793 (July 2026), also treat the rate as open.
- Best known results now: \(c\log n/n\le\mathrm{Fav}(\mathcal K_n)\le Cn^{-0.2500912}\). The upper bound is Lean-verified and unrefereed; the best refereed exponent is \(1/6-\delta\).
- Searches done: OpenAlex citing P052 (42; all 2024–2026 items opened); OpenAlex full text "four-corner Cantor set" (103); zbMATH "Favard length four corner Cantor" (10) and "Improved Power Laws Favard Length" (1, preprint); WebSearch (Favard length / four-corner Cantor / exponent 2026 / Lean formalization); a public code repository (FavardLength repository); 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=Fourier small-value and large-value combinatorics stall near exponent \(1/4\), and a better lower bound needs new geometry; suggested angle=mine the Lean-verified argument past \(1/4\) for a further gain, or improve Bateman–Volberg's \(\log n\) factor.
- 2026-12-21: **exponent settled; status word stays UNCLEAR.** C. Marshall, I. Uriarte-Tuero, "The Favard length of the four-corner Cantor set", arXiv:2612.32861v1 (20 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\le C(\log(n+2))^A/n\). With Bateman–Volberg: \(\mathrm{Fav}(\mathcal K_n)=n^{-1+o(1)}\), so \(p=1\). Complete proof checked line by line by two readers of this project, no gap (`catalog/recheck/sweep2_A.md`, block N040; `catalog/recheck/second_check_N040.md`). Open: the exact order between \(\log n/n\) and \((\log n)^A/n\); the claim \(\log n/n\) of Peng–Tang–Zheng is unrefereed and not checked here, therefore UNCLEAR and not PARTIALLY SOLVED. The line "Best known results now" above is superseded.
- 2026-12-22, 01:28 PT: **SOLVED (preprint).** Y. Peng, H. Tang, Z. Zheng, "The exact asymptotic for the Favard length of the four-corner Cantor set", Hexagon preprint 2612.01998v2 (14 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\sim\mathcal C\log n/n\) with \(\mathcal C=\frac{18}{\pi}\sum_{j\ge0}8^{-j}(1+16^{-j}/4)^{-3/2}=4.9016\ldots\). So \(\phi(n)=\log n/n\) and \(p=1\); the lower bound of Bateman–Volberg is sharp, and nothing of the question stays open. The text of the proof was read line by line by two readers of this project, no gap (`catalog/recheck/deep_check_N038_A.md`, `catalog/recheck/deep_check_N038_B.md`). Proposition 4.2 of the preprint rests there on a machine-checked certificate, which is not counted; this project replaced it by a proof with a small finite computation (`deep_check_N038_B.md`, Section 4; programs in `catalog/recheck/code_N038_B/`), which the other reader has checked, with a program of his own (02:37 PT). The line "Status" and the words on the claim and on the open order above are superseded.

### P052-Q2: Does \(\mathrm{Fav}(\mathcal K_n)\) decay like \(n^{-1}\)?
- Statement: is \(\mathrm{Fav}(\mathcal K_n)\le C/n\)?
- Status: SOLVED (negative).
- Evidence: Bateman–Volberg, "An estimate from below for the Buffon needle probability of the four-corner Cantor set", Math. Res. Lett. 17 (2010), no. 5, 959–967, doi 10.4310/MRL.2010.v17.n5.a12, proves \(\mathrm{Fav}(\mathcal K_n)\ge c\log n/n\). Dąbrowski (arXiv:2610.35502) notes the \(1/n\) rate "initially … was conjectured to be sharp. Surprisingly, Bateman and Volberg … found a geometric argument giving an extra \(\log\) factor".
- Most recent confirmation of openness: n/a.
- Best known results now: as in P052-Q1.
- Searches done: as in P052-Q1; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P052-Q3: Beating the \(n^{-1/4}\) barrier for the upper bound
- Statement: prove \(\mathrm{Fav}(\mathcal K_n)=O(n^{-p})\) for some \(p>1/4\).
- Status: SOLVED (preprint), since 2026-12-21; see the last two lines of this block. Earlier: UNCLEAR (claimed solved, machine-checked in Lean 4/Mathlib; unrefereed, with no refereed human-readable paper).
- Evidence:
  - Source: [public code repository] (Yongxi Lin; README: informal manuscripts written with an AI tool, Lean proof produced by AI agents; Sept 2026).
  - Theorem `Favard.favard_le_rpow_beyond_quarter : ∃ C > 0, ∀ n : ℕ, 1 ≤ n → favardLength n ≤ C * (n : ℝ) ^ (-(156307 / 625000 : ℝ))`. Here \(156307/625000=0.2500912\).
  - My own verification on 2026-12-06:
    - The definitions in `FavardLength/Defs.lean` are textually identical to `Challenge.lean`. `cantorApprox`, `fourCorner`, `proj θ p = p.1 cos θ + p.2 sin θ`, `projLength` and `favardLength = (∫_0^π projLength)/π` match the catalogue's \(\mathcal C_n\), \(\mathcal K_n\) and \(\mathrm{Fav}\) exactly.
    - `lake build Solution` (Lean v4.35.0-rc2, Mathlib v4.35.0-rc2) succeeded: 3254 jobs.
    - `#print axioms Favard.favard_le_rpow_beyond_quarter` lists only `[propext, Classical.choice, Quot.sound]`.
    - There is no `sorry`, `axiom` or `native_decide` outside the challenge file, and `comparator.json` permits only those three axioms.
- Caveat: the gain over \(1/4\) is \(9.1\cdot10^{-5}\). Marshall's arXiv paper withdrew its \(1/4\) claim and now claims only \(1/5\).
- Second claim (re-check of 2026-12-20): the AI-assisted unrefereed Hexagon preprint 2612.01998v2 (Peng–Tang–Zheng, Dec 2026; see P052-Q1) claims \(\mathrm{Fav}(\mathcal K_n)\le B\log n/n\), i.e. every exponent \(p<1\); not counted as solved.
- Most recent confirmation of openness: n/a.
- Best known results now: exponent \(0.2500912\) (Lean-verified).
- Searches done: WebSearch and a public code repository for Favard length Lean formalizations past 1/4; local Lean build; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed). Useful for the project as a verified base for pushing the exponent further.
- 2026-12-21: **SOLVED (preprint).** C. Marshall, I. Uriarte-Tuero, "The Favard length of the four-corner Cantor set", arXiv:2612.32861v1 (20 Dec 2026; unrefereed; automated assistance disclosed by the authors), Theorem 1.1: \(\mathrm{Fav}(\mathcal K_n)\le C(\log(n+2))^A/n\) for all \(n\ge1\), so every exponent \(p<1\) is admissible. Complete proof checked independently twice, line by line, no gap (`catalog/recheck/sweep2_A.md`, block N040; `catalog/recheck/second_check_N040.md`). The proof does not rest on a formalization or on a computation.
- 2026-12-22, 01:28 PT: the exact order is \(\log n/n\) (Peng–Tang–Zheng, preprint; see P052-Q1). So the bound of the previous line holds with \(A=1\), and the words "not counted as solved" on this preprint above are superseded.

### P053-Q1 / P083-Q1 / P097-Q1 / P104-Q2 / P108-Q1 / P110-Q2 / P111-Q1: Mateu–Prat–Verdera conjecture for non-integer \(s\)
- Statement: common core. For \(d\ge3\), \(s\in(1,d-1)\setminus\mathbb Z\) and non-atomic \(\mu\) with \(R^s_\mu\) bounded on \(L^2(\mu)\), show \(\int_Q\int_0^\infty(\mu(Q\cap B(x,r))/r^s)^2\frac{dr}{r}d\mu\le C\mu(Q)\) for all cubes \(Q\). Equivalently, \(\gamma_{s,+}\lesssim C_{\frac23(d-s),\frac32}\).
- How each formulation differs:
  - P053-Q1: capacity form \(\gamma_{s,+}(E)\le C\,C_{\frac23(d-s),\frac32}(E)\), for all non-integer \(s\in(0,d)\). The reverse inequality is proved in P053 for all \(s\).
  - P083-Q1: the two-sided \(\gamma_s\asymp\operatorname{cap}_{\Phi,s}\) with \(\Phi=t^2\), \(s\in(0,d)\setminus\mathbb N\). The lower bound is ENV; the upper bound is the content.
  - P097-Q1: the sharp \(p=2\) bound \(\int\mathbb W_2(\mu)\,d\mu\le C\|\mu\|\), stated for \(s\in(d-1,d)\) "and conjecturally all non-integer \(s\)".
  - P104-Q2: \(s\in(1,d)\setminus\mathbb Z\).
  - P108-Q1, P110-Q2 and P111-Q1: exactly the common core.
- Status: STILL OPEN for the common core (P108-Q1, P110-Q2, P111-Q1); PARTIALLY SOLVED for P053-Q1, P083-Q1 and P104-Q2; SOLVED as stated for P097-Q1.
  - P097-Q1 is SOLVED because it is stated for \(s\in(d-1,d)\).
  - P053-Q1, P083-Q1 and P104-Q2 are PARTIALLY SOLVED: the ranges \((0,1)\) and \((d-1,d)\) are done, and \((1,d-1)\setminus\mathbb Z\) is open.
  - P108-Q1, P110-Q2 and P111-Q1 are STILL OPEN.
- Evidence:
  - \(s\in(0,1)\): Mateu–Prat–Verdera, J. Reine Angew. Math. 578 (2005).
  - \(s\in(d-1,d)\): Jaye–Nazarov–Reguera–Tolsa (JNRT, = P111), Mem. AMS 266 (2020), no. 1293, doi 10.1090/memo/1293, arXiv:1602.02821.
    - Thm 1.1 gives \(L^2\)-boundedness \(\Leftrightarrow\) the Wolff energy condition.
    - The quantitative Thm 4.1 gives \(\sum_Q D_\mu(Q)^2\mu(Q)\le C(s,d)\mu(\mathbb R^d)\).
    - With Volberg's and Prat's \(\gamma_{s,+}\asymp\gamma_{op}\), this yields the capacity forms of P053-Q1 and P083-Q1 for \(s\in(d-1,d)\).
  - Results for all non-integer \(s\), but for larger operator classes or special supports:
    - all antisymmetric CZOs bounded \(\Leftrightarrow\) Wolff: Jaye–Nazarov, arXiv:1604.02014 (= P108);
    - Mattila–Preiss kernels or the square function \(\Leftrightarrow\) Wolff: JNT, Adv. Math. 339 (2018), doi 10.1016/j.aim.2018.09.025 (= P110);
    - uniformly disconnected supports: Reguera–Tolsa, Trans. AMS 368 (2016);
    - Cantor sets: Tolsa (JGA 2011), Eiderman–Volberg.
- Most recent confirmation of openness:
  - JNRT (Mem. AMS 2020): "Here we settle the case of \(s\in(d-1,d)\). The case of \(s\in(1,d-1)\backslash\mathbb Z\) remains open."
  - Jaye–Nazarov (arXiv:1604.02014): "It is an open problem whether the boundedness of the \(s\)-Riesz transform is equivalent to the Wolff energy condion (1.2) if \(s\in(1,d-1)\backslash\mathbb N\)."
  - No 2021–2026 paper revisits it: Tolsa ICM 2026 does not discuss non-integer \(s\); OpenAlex full text "Mateu-Prat-Verdera conjecture" returns only 2018 papers; arXiv and zbMATH show no post-2021 work on non-integer Riesz transforms.
- Best known results now: in \((1,d-1)\setminus\mathbb Z\) only Vihtilä's qualitative statement (lower density \(=0\) a.e.); even the ENV-type unboundedness is open (next block).
- Searches done: OpenAlex citing P053 (23), P083 (10), P097 (11+4), P104 (15), P108 (1), P110 (9), P111 (14).
  - OpenAlex full text "Mateu-Prat-Verdera conjecture" (2) and "Riesz transform of codimension smaller than one" (9).
  - arXiv `abs:"Riesz transform" AND abs:"non-integer"` (2), `all:` variant (5), `abs:"Wolff energy" AND abs:Riesz` (3), `abs:"s-Riesz transform"` (4), `abs:Riesz AND abs:"non-integer dimension"` (4), `abs:Riesz AND abs:"Wolff potential"` (7).
  - zbMATH "Riesz transform Wolff energy" (2), "Mateu Prat Verdera" (4), "non-integer Riesz transform" (7).
  - WebSearch (non-integer \(s\) / \(1<s<d-1\) / open problem 2024–2026); Tolsa's recent-papers page (nothing new).
  - All 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=for \(s<d-1\) there is no maximum principle and no positivity tool (MPV's curvature and JNRT's \((d-1,d)\) potential theory both fail); suggested angle=attack the easier gateways first: P118-Q1 (maximum principle), P108-Q2 (homogeneous kernels) and P104-Q1(a) (reflectionless \(\Rightarrow0\)).
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit, blind reconstruction, third reading; `targets/riesz-square-function/AUDIT.md`): the conjecture is true for all non-integer \(s\) if \(d\le11\), and for \(\min(s,d-s)\le s_d\) if \(d\ge12\) (\(s_d>3\), \(s_{12}=5.35\ldots\), \(s_d\to3\)), in all seven formulations. Open: \(d\ge12\), \(s_d<s<d-s_d\).
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`): the conjecture is true for all non-integer \(s\) if \(d\le50\), and in every dimension for \(s\le13\) and for \(d-s\le3\) (and for some further pairs), in all seven formulations. Open: \(d\ge51\), \(s>13\), \(d-s>3\) (some of these pairs are also settled). The method (positive semi-definite three-point kernels) cannot cover all of them: for \(s\ge62\), \(d-s\ge36\) and for \(s\ge32\), \(d-s\ge60\) only the trivial decomposition exists; this is no evidence against the statement.
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (hostile audit and blind reconstruction VALID; `targets/square-function-sio-direct/AUDIT.md`, Part 3): if \(1<\kappa<d-1\) and \((\kappa,d)\) has a positive three-point kernel that is a finite sum of monomials in the squared distances, then its Fourier transform in \(y-x\), \(z-x\) is a positive kernel for \((d-\kappa,d)\). So the conjecture is true for all non-integer \(s\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(d-s\le13\) (and for some further pairs), in all seven formulations. Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled). Limits of three-point arguments (`targets/riesz-forms-higher-degree/AUDIT.md`, two checks VALID): a non-negative remainder in the identity never helps; and for \(s\ge62\), \(d-s\ge36\) and for \(s\ge32\), \(d-s\ge60\) the symmetry, the positivity and the growth of the pair and triple correlations of a measure alone do not bound the oscillation of the density. This is no evidence against the statement. Credit added to the sheet: Chousionis–Prat–Tolsa (IMRN 2016), Theorem 1.1, density differences.
- 2026-12-22, 09:29 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (hostile audits and blind reconstructions VALID; `targets/riesz-null-forms-integer/AUDIT.md`, Part 2): the conjecture is true for all non-integer \(s\) if \(d\le57\), and in every dimension for \(s\le14\) and for \(d-s\le14\) (and for some further pairs), in all seven formulations. New: integration over one more variable turns a three-point kernel of order 15 that is not positive into one of order 14 that is positive in every dimension; seven further rational kernels in dimension 60 and one in dimension 65; positivity by exact computations. Open: \(d\ge58\), \(s>14\), \(d-s>14\) (some of these pairs are also settled). The limits of the method are unchanged.

### P075-Q1 / P092-Q1: Unboundedness of the \(s\)-Riesz transform of \(s\)-dimensional measures for non-integer \(s\in(1,d-1)\)
- Statement: for \(d\ge3\), \(s\in(1,d-1)\setminus\mathbb Z\) and a finite \(\mu\ne0\) with \(\mathcal H^s(\operatorname{supp}\mu)<\infty\), is \(R^s_\mu\) necessarily unbounded on \(L^2(\mu)\), equivalently \(\|R^s\mu\|_{L^\infty(m_d)}=\infty\)?
- How each formulation differs: none in substance. P075-Q1 is phrased via \(\|R\mu\|_{L^\infty(m_d)}\); P092-Q1 via \(L^2(\mu)\)-boundedness under the growth \(\mu(B(x,r))\le\Lambda r^s\) ("property (†)").
- Status: STILL OPEN.
- Evidence:
  - \(s\in(0,1)\): Prat (IMRN 2004), also via MPV.
  - \(s\in(d-1,d)\): Eiderman–Nazarov–Volberg (P075, \(d=2\), J. Anal. Math. 2014); general \(d\) by Jaye–Nazarov (no nonzero reflectionless measures) and JNRT.
  - Positive lower density, any non-integer \(s\): Vihtilä.
- Most recent confirmation of openness:
  - Jaye–Nazarov II, JEMS 21 (2019), doi 10.4171/jems/844, arXiv:1507.08329: "For \(s\in(1,d-1)\) with \(s\notin\mathbb Z\) even showing that this qualitative property holds remains an open problem."
  - Eiderman–Nazarov (Operator Theory volume, 2018, doi 10.1007/978-3-319-59078-3_12, arXiv:1701.04500): "The obstacle for extension of this result to all noninteger \(s\) between \(1\) and \(d-1\) is the lack of the maximum principle."
  - Prat–Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015): "(1.2) remains open for non-integer values \(s\in(1,d-1)\)."
  - No progress found 2019–2026.
- Best known results now: only the ranges \((0,1)\) and \((d-1,d)\).
- Searches done: OpenAlex citing P075 (37) and P092 (2); arXiv and zbMATH as in the MPV block; WebSearch "s-Riesz transform unbounded s-dimensional measure non-integer 1<s<d-1 open problem 2024 2025 2026 …"; 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=the reduction to totally lower-irregular measures needs a maximum principle for \(R^*\) of vector measures; suggested angle=go through the Jaye–Nazarov reduction to P104-Q1(a), i.e. no nonzero reflectionless measures.
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (same records as P053-Q1): both forms are true for all non-integer \(s\) if \(d\le11\), and for \(\min(s,d-s)\le s_d\) if \(d\ge12\). Open: \(d\ge12\), \(s_d<s<d-s_d\).
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as P053-Q1): both forms are true in the range of the last line of P053-Q1. Open: \(d\ge51\), \(s>13\), \(d-s>3\) (some of these pairs are also settled).
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): both forms are true for all non-integer \(s\in(1,d-1)\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(d-s\le13\) (and for some further pairs). Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled).
- 2026-12-22, 09:29 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): both forms are true for all non-integer \(s\in(1,d-1)\) if \(d\le57\), and in every dimension for \(s\le14\) and for \(d-s\le14\) (and for some further pairs). Open: \(d\ge58\), \(s>14\), \(d-s>14\) (some of these pairs are also settled).

### P082-Q1 / P110-Q1: David–Semmes problem in codimension > 1 (AD-regular case)
- Statement: for integers \(2\le n\le d-2\), is every \(n\)-AD-regular \(\mu\) on \(\mathbb R^d\) with \(L^2(\mu)\)-bounded \(n\)-Riesz transform uniformly \(n\)-rectifiable?
- How each formulation differs: P082-Q1 asks for uniform rectifiability. P110-Q1 asks for the \(\beta^2\)-Carleson condition \(\int_Q\int_0^{\ell(Q)}\beta_{\mu|Q}(B(x,r))^2\frac{dr}{r}d\mu\le C\mu(Q)\). These are equivalent for AD-regular measures (David–Semmes), so it is the same problem.
- Status: SOLVED (preprint), since 2026-12-21; see the last line of this block. Earlier: UNCLEAR (claimed solved; unrefereed; the main theorem is formally verified in Lean).
- Evidence:
  - Unrefereed preprint, "Riesz transforms and uniform rectifiability in higher codimension". Preprint dated 2026-09-24, released 2026-10-06, DOI 10.83295/x64v-efgw; [public code repository], `preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf`.
  - Theorem 1.3: "Let \(d\ge4\) and \(2\le n\le d-2\) be integers. Let \(\mu\) be an \(n\)-Ahlfors–David regular Radon measure on \(\mathbb R^d\) satisfying (1.2). Then \(\mu\) is uniformly \(n\)-rectifiable … Its constants \(\theta\) and \(M\) can be chosen in terms of \(d,n,C_{AD}\) and \(C_R\) alone."
    - (1.2) is a uniform \(L^2(\mu)\) bound for all hard truncations.
    - Uniform rectifiability is in the big-pieces-of-Lipschitz-images-of-\(n\)-balls sense.
  - Lean formalization:
    - Statement `lean/ComparatorChallenges/RieszQuantitative.lean`; proof module `OAI.RieszRectifiability.quantitative_higher_codimension_riesz_rectifiability` (about 824 files, 65.6k lines).
    - Third-party comparator run of 2026-10-26 "accepted" ([public website], family 081). That page warns: "Nobody has checked whether the Lean statements say what the paper claims."
    - I checked the Lean statement myself and it is faithful: kernel \((x-y)/|x-y|^{n+1}\); truncations over \(\{\varepsilon<|x-y|\}\); AD-regularity with constant \(C_{AD}\) on admissible radii; uniform \(L^2\) truncation bound \(C_R\); conclusion "\(\exists\theta>0,M\): every ball \(B(x,r)\), \(x\in\operatorname{supp}\mu\), contains \(\ge\theta r^n\) mass of an \(M\)-Lipschitz image of an \(n\)-ball".
    - I did not rebuild the Lean project of that preprint (about 1 GB, 15 external dependencies).
  - Reception:
    - Hoffman–Jaye, arXiv:2510.26934 (revised 2026): "a recent preprint … claims a positive resolution".
    - Hoffman–Hyde–Mourgoglou, arXiv:2610.42142 (Oct 2026): "unrefereed 2026 claims a solution to the remaining cases \(2\le n\le d-2\)".
    - vibemathed.com: "No independent mathematician has checked this yet."
  - Just before the claim, both Tolsa arXiv:2509.26547 (Sept 2025: "For other values of \(n\), this is still an open problem") and Tolsa ICM 2026 (July 2026: "The David-Semmes problem is still open when \(n\) is an integer such that \(1<n<d-1\)") listed it as open.
- Most recent confirmation of openness: n/a (claimed solved); refereed status pending.
- Best known results now: the full range is claimed. Refereed results: \(n=1\) (Mattila–Melnikov–Verdera 1996), \(n=d-1\) (Nazarov–Tolsa–Volberg, Acta Math. 2014), and for all \(n\) under variation hypotheses (Mas–Tolsa).
- Searches done: OpenAlex citing P082 (148) and P110 (9); OpenAlex full text "David-Semmes problem" (24); arXiv `all:"David-Semmes" AND abs:Riesz` (3), `abs:"Riesz transform" AND abs:codimension` (4); zbMATH "Riesz transform uniform rectifiability codimension" (5) and "BAUPP BWGL" (1); WebSearch (including MathOverflow phrasing); a public code repository; WebFetch of the mathcommunity page; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed modulo refereeing); key difficulty=none left for the project; suggested angle=if useful, audit how the an unrefereed 2026 preprint proof bypasses the maximum principle (relevant to P082-Q2 and P086-Q1).
- 2026-12-21: **SOLVED (preprint).** "Riesz transforms and uniform rectifiability in higher codimension", dated 24 Sep 2026, released 6 Oct 2026, DOI 10.83295/x64v-efgw (56 pp.; unrefereed; no human author is named; automated assistance disclosed by the authors), Theorem 1.3: for \(d\ge4\) and \(2\le n\le d-2\), an \(n\)-AD-regular \(\mu\) with uniformly bounded hard truncations of the \(n\)-Riesz transform on \(L^2(\mu)\) is uniformly \(n\)-rectifiable, with constants depending only on \(d,n,C_{AD},C_R\). The complete proof was read line by line by two readers of this project, independently of each other; no gap (`catalog/recheck/deep_check_N046_A.md`, `catalog/recheck/deep_check_N046_B.md`). The status does not rest on the formalization. Not covered: measures without lower regularity (P086-Q1, P049-Q1). No objection known.
- 2026-12-22, 09:29 PT: status unchanged (SOLVED (preprint), all pairs). Own addition on the sheet: an independent proof by a different method (a sum of non-negative square functions) for all pairs with \(d\le59\), and in every dimension for \(n\le14\) and for \(n\ge d-14\) (hostile audits and blind reconstructions VALID; `targets/riesz-square-function/AUDIT.md`, `targets/riesz-null-forms-integer/AUDIT.md`). It does not use the preprint.

### P086-Q1: Rectifiability from a bounded \(n\)-Riesz transform in codimension > 1, non-AD-regular version
- Statement: for integers \(1<n<d-1\) and \(E\subset\mathbb R^d\) with \(0<\mathcal H^n(E)<\infty\), does \(L^2(\mathcal H^n|_E)\)-boundedness of the \(n\)-Riesz transform imply that \(E\) is \(n\)-rectifiable?
- Status: STILL OPEN. Ingredient (a), David–Semmes for AD-regular measures, is now claimed; ingredient (b), the ENV-type unboundedness when the lower density vanishes a.e. in codimension > 1, is open.
- Evidence: the codimension-1 proof (P086 = Nazarov–Tolsa–Volberg, Publ. Mat. 58 (2014)) needs both (a) and (b). The unrefereed 2026 preprint treats only AD-regular measures; grep finds no lower-density or non-AD-regular statement in it.
- Most recent confirmation of openness:
  - Tolsa ICM 2026 (arXiv:2607.16457) states the \(\mathcal H^n(E)<\infty\) theorem only for "\(n=1\) or \(n=d-1\)": "In the case \(n=1\), this result was proved … by Léger … The case \(n=d-1\), \(d>2\), is again due to Nazarov, the author, and Volberg."
  - Nothing after the unrefereed 2026 claim addresses (b).
- Best known results now: \(n=1\) and \(n=d-1\) only, plus the claimed AD-regular case.
- Searches done: OpenAlex citing P086 (61); OpenAlex full text "David-Semmes problem" (24); grep of the unrefereed 2026 preprint for lower-density and non-AD-regular statements (none); 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=(b) needs a maximum principle for \(R^*\) in codimension > 1, or a new bypass; suggested angle=check whether an unrefereed 2026 preprint's bypass adapts to the ENV/Pajot reduction.
- 2026-12-21: status unchanged (STILL OPEN). Ingredient (a) is now known (P082-Q1, SOLVED (preprint)); it covers AD-regular measures only. With the Main Lemma 2.1 of P086, which is proved in \(\mathbb R^d\) for every \(d\), it follows that \(E\) is \(n\)-rectifiable if, in addition, the lower density \(\theta^n_*(x,\mathcal H^n|_E)\) is positive for \(\mathcal H^n\)-a.e. \(x\in E\). So the question is now equivalent to ingredient (b), for sets whose lower density vanishes a.e. (remark on the sheet N050).
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (same records as P053-Q1): yes for all \(1<n<d-1\) if \(d\le11\); for \(d\ge12\) if \(\min(n,d-n)\le3\), if \(\min(n,d-n)=4\) and \(d\le15\), and if \(\min(n,d-n)=5\) and \(d=12\). Open: the other pairs (first one \(n=6\), \(d=12\)), and there only sets with vanishing lower density.
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as P053-Q1): yes for all \(1<n<d-1\) if \(d\le52\), and in every dimension for \(n\le13\) and for \(d-n\le3\) (and for some further pairs). Open: \(d\ge53\), \(n\ge14\), \(d-n\ge4\) (some of these pairs are also settled; the first open one is \(n=20\), \(d=53\)), and there only sets with vanishing lower density. The method (positive semi-definite three-point kernels) cannot cover all of them: for \(n\ge62\), \(d-n\ge36\) and for \(n\ge32\), \(d-n\ge60\) only the trivial decomposition exists; this is no evidence against the statement.
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): yes for all \(1<n<d-1\) if \(d\le53\), and in every dimension for \(n\le13\) and for \(d-n\le13\) (and for some further pairs). Open: \(d\ge54\), \(n\ge14\), \(d-n\ge14\) (some of these pairs are also settled; the first open ones are \(d=54\), \(20\le n\le34\)), and there only sets with vanishing lower density.
- 2026-12-22, 09:29 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): yes for all \(1<n<d-1\) if \(d\le59\), and in every dimension for \(n\le14\) and for \(d-n\le14\) (and for some further pairs). Open: \(d\ge60\), \(n\ge15\), \(d-n\ge15\) (some of these pairs are also settled; the first open ones are \(d=60\), \(n=18,20,\dots,42\)), and there only sets with vanishing lower density.

### P091-Q1: Flatness of AD-regular reflectionless measures for the \(n\)-Riesz transform (higher-dimensional Jaye–Nazarov scheme)
- Statement: is every nonzero "good" \(n\)-AD-regular measure in \(\mathbb R^d\) that is reflectionless for the \(n\)-Riesz transform of the form \(c\mathcal H^n|_L\), for an \(n\)-plane \(L\)?
- Status: STILL OPEN.
- Evidence:
  - \(n=1\): Jaye–Nazarov (P091 itself).
  - Partial, for \(1\le n<d\): Chen–Liu–Liu, "Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs", arXiv:2609.32179 (2026). Under polynomial growth and a large-scale lower mass bound, they prove flatness in two cases:
    - Lipschitz-graph measures with finite \(\dot H^{1/2}\) energy and \(L^2\)-perturbed density;
    - measures that are flat outside a compact set.
  - The an unrefereed 2026 preprint David–Semmes claim does not settle this: uniform rectifiability does not force flatness of reflectionless measures.
- Most recent confirmation of openness:
  - Tolsa ICM 2026, Question 4.10: "Only in the case \(n=1\) is the answer to this question known, and it is true, as shown by Jaye and Nazarov".
  - Tolsa arXiv:2512.14534 (Dec 2025): "It is not known if they are all \(n\)-flat even in the \(n\)-Ahlfors regular case with \(n=d-1\)".
  - Chen–Liu–Liu (2026): "That survey records the classification for \(n=1\) and lists the case \(2\le n\le d-1\) as open, including the AD-regular codimension-one case."
- Best known results now: \(n=1\) in full; special classes (Chen–Liu–Liu) for all \(n\).
- Searches done: OpenAlex citing P091 (8); OpenAlex full text "reflectionless measures" (50); arXiv `abs:reflectionless AND abs:Riesz` (4); zbMATH "reflectionless Riesz" (9) and "Riesz transform reflectionless" (7); WebSearch; 2026-12-06.
- Attack assessment: precision=precise; tractability=low (medium for subclasses); key difficulty=no curvature or monotonicity identity for \(n\ge2\); suggested angle=remove the finite-\(\dot H^{1/2}\) assumption in Chen–Liu–Liu's graph rigidity.
- 2026-12-21: status unchanged (STILL OPEN). The solution of P082-Q1 (preprint) gives uniform rectifiability of good AD-regular measures, not flatness. Its Theorem 6.4 and Lemma 3.3 give, for every \(n\): an AD-regular reflectionless measure whose support is flat at infinity is flat (short derivation on the sheet N051; not stated in the preprint).
- 2026-12-22: status unchanged (STILL OPEN), but **solved for \(n=d-1\) by this project (verified; sheet N051, `targets/constant-potential-flat/AUDIT.md`).** Every \((d-1)\)-AD-regular reflectionless measure on \(\mathbb R^d\), \(d\ge2\), is \(c\mathcal H^{d-1}|_L\) with a hyperplane \(L\); no \(L^2(\mu)\) bound is needed. For every \(1\le n<d\), an \(n\)-AD-regular reflectionless measure is flat if one blow-down is close to an \(n\)-plane. No earlier result for \(n=d-1\), \(d\ge3\), was found (searches of 21 December 2026), so the quotations above are out of date for this case. Open: \(2\le n\le d-2\) for measures without such a blow-down. P082-Q1 does not settle it: flatness of all these measures implies the David–Semmes theorem (P104, Prop. 3.1); no argument in the other direction is known.
- 2026-12-22, 03:58 PT: status unchanged (STILL OPEN). **Further cases for \(2\le n\le d-2\) by this project** (hostile audit and blind reconstruction VALID; sheet N051, `targets/constant-potential-flat/AUDIT.md`, second part): an \(n\)-AD-regular reflectionless measure is flat if its support lies in an \((n+1)\)-plane or if \(\mu(B(x,r))/r^n\) is almost constant on the support; for \(d\le11\) or \(\min(n,d-n)\le3\) also if it is conical, if its potential is bounded below by an affine function, or if the singular set of the support has locally finite \(\mathcal H^{n-1}\) measure (in particular for \(C^1\) supports). Open: \(2\le n\le d-2\) in general.
- 2026-12-22, 04:24 PT: status unchanged (STILL OPEN). **Further cases for \(2\le n\le d-2\) by this project** (hostile audit and blind reconstruction VALID; sheet N051, Theorem 4, `targets/reflectionless-higher-codimension/AUDIT.md`). Let \(d\le11\) or \(\min(n,d-n)\le3\). An \(n\)-AD-regular reflectionless measure is flat if the boundary modulo 2 of its support has locally finite mass, for example if the support is a Lipschitz graph or a bi-Lipschitz image of \(\mathbb R^n\). If it is not flat, the singular set \(S\) of the support is not empty and \(\mathcal H^{n-1}(S\cap B)=\infty\) for every ball \(B\) centred on \(S\). Open: \(2\le n\le d-2\) in general.
- 2026-12-22, 04:51 PT: status unchanged (STILL OPEN). **Size of the singular set, by this project** (hostile audit and blind reconstruction VALID; sheet N051, Theorem 5, `targets/reflectionless-higher-codimension/AUDIT.md`, parts 2 and 3). Let \(d\le11\) or \(\min(n,d-n)\le3\). If an \(n\)-AD-regular reflectionless measure is not flat, then its singular set \(S\) has Hausdorff dimension at least \(n-1+\alpha\) in every ball centred on \(S\), with \(\alpha>0\) depending only on \(d,n\) and the regularity constants. Open: \(2\le n\le d-2\) in general.
- 2026-12-22, 09:11 PT: status unchanged (STILL OPEN). **First variation of the support (all pairs) and cones for more pairs, by this project** (hostile audit and blind reconstruction VALID; sheet N051, Theorems 6 and 7, `targets/reflectionless-positive-pairs/AUDIT.md`). For all \(2\le n<d\) an \(n\)-AD-regular reflectionless measure with support \(G\) is flat if \(\mathcal H^n|_G\) is a stationary varifold (it is enough that one level piece of the potential, for example one component of the regular part, is stationary), if \(G\) is a locally finite union of convex polyhedra, or if \(G\) is a closed \(C^2\) submanifold with mean curvature in \(L^n\); in general the first variation of \(G\) is at least \(c\,r^{n-1}\) in every ball \(B(x,r)\) centred at a singular point. If \(n\ge3\) and the restriction on the pair holds for \((n-1,d-1)\), for example if \(n=4\), then a conical measure that is not flat is singular exactly at its vertex. The restriction in the lines above can be weakened to: \(d\le11\), or \(\min(n,d-n)\le3\), or \(\min(n,d-n)=4\) and \(d\le15\), or \(\min(n,d-n)=5\) and \(d=12\) (`paper/reflectionless-higher-codimension`). Open: \(2\le n\le d-2\) in general; for the pairs with \(\min(n,d-n)=4\), \(d\ge16\), with \(\min(n,d-n)=5\), \(d\ge13\), and with \(\min(n,d-n)\ge6\) even for Lipschitz graphs and for conical measures.

### P082-Q2 / P083-Q3 / P118-Q1: Maximum principle for Riesz transforms below codimension 1
- Statement: common core. Is there \(C=C(d,s)\) with \(\sup_{\mathbb R^d}|R^s\mu|\le C\sup_{\operatorname{supp}\mu}|R^s\mu|\) for positive \(\mu\) with continuous compactly supported density and \(1\le s<d-1\)? More broadly: is there any substitute usable in the ENV/NToV scheme?
- How each formulation differs:
  - P118-Q1: exactly the positive-density inequality for \(1\le s<d-1\), integer or not.
  - P083-Q3: an analogue for \(s<d-1\) of Prop. `maxp`, i.e. the maximum of \(V(R\omega)+R^*(g\omega)\) is attained on \(\operatorname{supp}\omega\), even in a weak form with a constant.
  - P082-Q2: an analogue, for \(n\)-Riesz transforms in \(\mathbb R^d\) with \(n\le d-2\), of the codimension-1 principle for \(R^*(\psi m)\) with a vector field \(\psi\) (a signed setting).
  - Eiderman–Nazarov show the signed version fails (\(d=5\), \(s=2\)) and the componentwise version fails for \(0<s<d-1\). So P082-Q2 and P083-Q3 must be read as asking for some usable substitute.
- Status: STILL OPEN (all three).
- Evidence: Eiderman–Nazarov, "On the maximum principle for the Riesz transform", Operator Theory volume (2018), doi 10.1007/978-3-319-59078-3_12, arXiv:1701.04500. It proves the inequality for \(0<s<1\), and for radial \(\mu\) for all \(s\), and gives the counterexamples above. OpenAlex lists 0 citing works for P118 (both versions).
- Most recent confirmation of openness:
  - Tolsa ICM 2026: "The main obstacle to answer this question by the same techniques as in [NToV] is the absence of a suitable maximum principle for functions of the form \(\mathcal R^n\eta\) for \(n<d-1\)."
  - Eiderman–Nazarov: "This relation was known for \(d-1\le s<d\), and is still an open problem in the general case."
  - For P082-Q2's motivation only (David–Semmes), the unrefereed 2026 preprint claims a bypass.
- Best known results now: \(0<s<1\), radial measures, and \(s\ge d-1\).
- Searches done: OpenAlex citing P118 (0 + 0) and P083 (10); OpenAlex full text "maximum principle for the Riesz transform" (3); arXiv `abs:"maximum principle" AND abs:"Riesz transform"` (2), `abs:"Riesz transforms" AND abs:"maximum principle"` (2); zbMATH "maximum principle Riesz transform" (13, only Eiderman–Nazarov relevant); WebSearch (maximum principle / Riesz transform / open); 2026-12-06.
- Attack assessment: precision=precise for P118-Q1, semi for P082-Q2 and P083-Q3; tractability=medium for P118-Q1 (numerical counterexample search or special classes), low for the others; key difficulty=for \(s<d-1\), \(R^s\mu\) is not the gradient of a potential with a comparison principle; suggested angle=first search numerically for counterexamples in \(d=3\), \(s\in[1,2)\) (densities on shells and annuli), then try superharmonic majorants as in the radial proof.
- 2026-12-21: status unchanged (STILL OPEN). P082-Q1 is solved (preprint) without a maximum principle, for AD-regular measures; this does not concern the maximum principle itself. A substitute is still missing for measures with vanishing lower density (P086-Q1, P075-Q1).
- 2026-12-22, 04:51 PT: status unchanged (STILL OPEN). **P118-Q1 proved for \(1<s<4/3\) in every dimension \(d\ge3\), and for \(4/3\le s<4/3+\eta_d\) with a non-explicit \(\eta_d>0\), by this project** (two hostile audits and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`; sheet N047). The proof is the compactness argument of Eiderman–Nazarov (2018) together with the new theorem on P104-Q1(a). Open: \(s=1\) and \(s\in[4/3+\eta_d,d-1)\). The wider questions P082-Q2 and P083-Q3 are not touched.
- 2026-12-29, 16:38 PT: status unchanged (STILL OPEN). **P118-Q1 proved for \(s=1\) in every dimension \(d\ge2\), by this project** (hostile audit and blind reconstruction VALID; `targets/riesz-reflectionless-additions/AUDIT.md`, Part A; sheet N047; for \(d=2\) known): \(\sup_{x,r}\mu(B(x,r))/r\le C(d)\sup_{\operatorname{supp}\mu}|R^1\mu|\), hence \(\sup_{\mathbb R^d}|R^1\mu|\le C'(d)\sup_{\operatorname{supp}\mu}|R^1\mu|\) for \(\mu\ge0\) with continuous density of compact support. Credit: Eiderman–Nazarov (compactness), Mateu–Prat–Verdera (positivity of the symmetrized scalar kernels). With the earlier result the principle holds for \(1\le s<4/3+\eta_d\). Open: \(4/3+\eta_d\le s<d-1\).

### P083-Q2: Power-type instead of logarithmic dependence on the number of large-density scales
- Statement: for \(s\in(d-1,d)\) and finite \(\mu\) with \(\|R^s\mu\|_{L^\infty(m_d)}\le1\), is \(\mu\{x:\mathcal L(E(x,\Delta))>T\}\le C(\Delta)T^{-\kappa}\mu(\mathbb R^d)\) for some \(\kappa>0\)? Here \(E(x,\Delta)=\{r:\mu(B(x,r))>\Delta r^s\}\) and \(\mathcal L=dr/r\).
- Status: SOLVED (yes, with \(\kappa=1\) and \(C(\Delta)\lesssim\Delta^{-2}\)). This is an immediate corollary of JNRT that no paper states explicitly.
- Evidence:
  - JNRT, Mem. AMS 266 (2020), arXiv:1602.02821, Theorem 4.1. Let \(s\in(d-1,d)\) and let \(\mu\) be finite with growth. If \(|\langle\mathcal R(f\mu),1\rangle_\mu|\le\|f\|_{L^2(\mu)}\sqrt{\mu(\mathbb R^d)}\) for all mean-zero \(f\in\operatorname{Lip}_0\), then \(\sum_{Q\in\mathcal D}D_\mu(Q)^2\mu(Q)\le C\mu(\mathbb R^d)\) "where \(C>0\) depends only on \(s\) and \(d\)".
  - From \(\|R\mu\|_{L^\infty}\le1\), standard arguments give:
    - the growth bound \(\mu(B(x,r))\le Cr^s\);
    - \(\sup_\varepsilon\|R_\varepsilon\mu\|_{L^\infty(\mu)}\le C\), by comparing \(R_\varepsilon\mu(x)\) with the average of \(R\mu\) over \(B(x,\varepsilon)\);
    - by antisymmetry, \(|\langle R(f\mu),1\rangle_\mu|\le C\|f\|_{L^1(\mu)}\le C\|f\|_{L^2(\mu)}\sqrt{\mu(\mathbb R^d)}\).
  - Hence \(\int\mathcal W^\mu\,d\mu\le C(s,d)\mu(\mathbb R^d)\), with the dyadic and continuous Wolff energies comparable. Since \(\mathcal W^\mu(x)\ge\Delta^2\mathcal L(E(x,\Delta))\), Chebyshev gives \(\mu\{\mathcal L(E(x,\Delta))>T\}\le C\Delta^{-2}T^{-1}\mu(\mathbb R^d)\). The catalogue entry already notes that the conjectured bound (1.3) would give exactly this.
  - What remains is the same bound for \(s\in(1,d-1)\setminus\mathbb Z\), which is part of the MPV block; there even the logarithmic version is unknown.
- Most recent confirmation of openness: n/a.
- Best known results now: \(\kappa=1\) for \(s\in(d-1,d)\).
- Searches done: OpenAlex citing P083 (10); P111 source grep (`/workspace/data/src/P111/main.tex`, Theorem `thm`, line about 445); 2026-12-06.
- Attack assessment: precision=semi; tractability=n/a (closed).

### P069-Q1: Is the pivotal condition necessary for two-weight boundedness of the Hilbert transform?
- Statement: if \(H_\mu:L^2(\mu)\to L^2(\nu)\) is bounded, must the pivotal condition \(\sum_\alpha P_{I_\alpha}(\chi_{I\setminus I_\alpha}\mu)^2\nu(I_\alpha)\le P\mu(I)\) (and its dual) hold?
- Status: SOLVED (negative).
- Evidence: Lacey–Sawyer–Uriarte-Tuero, "A two weight inequality for the Hilbert transform assuming an energy hypothesis", J. Funct. Anal. 263 (2012), DOI 10.1016/j.jfa.2012.04.019, arXiv:1001.4043: a counterexample shows that the pivotal condition is not necessary. The final characterization (next block) uses energy conditions instead. (Correction 2026-12-06, link check: this was earlier attributed to arXiv:1108.2319, which is a different paper by Lacey–Sawyer–Shen–Uriarte-Tuero and does not contain the counterexample.)
- Most recent confirmation of openness: n/a.
- Best known results now: complete characterization (P069-Q2).
- Searches done: OpenAlex citing P069 (89); zbMATH "two weight Hilbert transform" (161, the main items checked); WebSearch; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P069-Q2: Two-weight T1 theorem for the Hilbert transform with no extra assumptions
- Statement: for arbitrary positive \(\mu,\nu\) on \(\mathbb R\), is \(H_\mu:L^2(\mu)\to L^2(\nu)\) bounded iff the two interval testing conditions and \(\sup_{z\in\mathbb C_+}P_\mu(z)P_\nu(z)<\infty\) hold?
- Status: SOLVED.
- Evidence:
  - Lacey–Sawyer–Shen–Uriarte-Tuero, Duke Math. J. 163 (2014) 2795–2820, doi 10.1215/00127094-2826690, and Lacey, Duke Math. J. 163 (2014) 2821–2840, doi 10.1215/00127094-2826799: the characterization for measures without common point masses.
  - Hytönen, "The two-weight inequality for the Hilbert transform with general measures", Proc. LMS 117 (2018) 483–526, doi 10.1112/plms.12136: general measures.
- Most recent confirmation of openness: n/a.
- Best known results now: complete.
- Searches done: as in P069-Q1; 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P069-Q3: A direct proof that \(A_2\) implies Helson–Szegő
- Statement: give a direct, constructive proof that \(w\in A_2\) implies \(\log w=u+Hv\) with \(u,v\in L^\infty\) and \(\|v\|_\infty<\pi/2\), without passing through \(L^2(w)\)-boundedness of \(H\).
- Status: SOLVED (preprint) (re-check of 2026-12-20; was UNCLEAR: a solution was claimed but unrefereed, and the question is methodological).
- Re-check of 2026-12-20 (`catalog/recheck/B.md`, then the independent second check `catalog/recheck/second_check_N044.md`): the whole preprint was read with no gap found. The direction A₂ ⇒ HS is Proposition 3.1; its key estimate |∫ f log w| ≤ M‖f‖₁ + (π/2+η)‖Hf‖₁ (Prop. 2.8) comes from an explicit superharmonic function, and no step uses a weighted norm inequality for H. Hahn–Banach then gives u, v with ‖v‖∞ ≤ α(Q_w) < π/2, π/2 − α ≍ 1/Q_w: direct and quantitative, not constructive. The circle-to-line transfer (Cayley map) is routine. Authors: three harmonic analysts with refereed work on weighted inequalities; no disclosure of automated tools; only v1, no citing work, comment or dispute. The verbatim source asks only for a direct proof ("no direct proof that (HMW) implies (HS)"); "constructive" in the statement above is the catalogue's paraphrase.
- Evidence: Grigoriadis–Paparizos–Psaromiligkos, "A direct proof of the equivalence of the \(A_2\) and the Helson–Szegő conditions", arXiv:2610.32922 (Oct 2026; zbMATH preprint record 903225469). They work on \(\mathbb T\), which is equivalent to \(\mathbb R\) by conformal invariance of the Poisson-\(A_2\) formulation. The argument uses a Bellman-type superharmonic function plus a Hahn–Banach step, so it is direct but not constructive.
- Most recent confirmation of openness: Garnett's 2017 slides posed it (found earlier in this check); the 2026 preprint is the only claim found.
- Best known results now: the claimed direct proof above.
- Searches done: zbMATH "Helson-Szego A2" (2); OpenAlex full text "Helson-Szegő condition" (18); WebSearch (A2 / Helson–Szegő / direct proof); 2026-12-06.
- Attack assessment: precision=vague; tractability=medium (check the preprint, or extract a constructive version); key difficulty=making the Hahn–Banach step explicit; suggested angle=referee the 2026 preprint before doing anything else.

### P085-Q1: Hofmann's local Tb problem without buffering, super-duality range
- Statement: for a CZO on \(\mathbb R^d\) with accretive systems \(b^1_Q\in L^p\), \(b^2_Q\in L^q\), \(1/p+1/q>1\), supported in \(Q\), and unbuffered testing \((\fint_Q|Tb^1_Q|^{q'})^{1/q'}\lesssim1\), \((\fint_Q|T^*b^2_Q|^{p'})^{1/p'}\lesssim1\), is \(T\) bounded on \(L^2\)?
- Status: PARTIALLY SOLVED.
- Evidence:
  - Buffered testing (on \(2Q\)), full range: Hytönen–Nazarov (P085, Adv. Math. 2020).
  - Unbuffered, beyond duality for \(1/p+1/q<1+1/(n\max\{p,q\})\): Martikainen–Mourgoglou–Tolsa, "Improved Cotlar's inequality in the context of local Tb theorems", JFA 274 (2018), doi 10.1016/j.jfa.2017.12.013.
  - Merlo–Mourgoglou–Puliatti, arXiv:2610.40135 (Oct 2026), extend this to general kernels and metric measure spaces and prove the maximal-truncation version for all \(p,q\).
  - The fixed-truncation unbuffered theorem in the full range \(1/p+1/q>1\) remains open.
- Most recent confirmation of openness: Merlo–Mourgoglou–Puliatti (2026): "We do not know whether the unbuffered fixed-truncation theorem holds in this generality for the full range \(1<p,q\le\infty\)."
- Best known results now: the range \(1/p+1/q<1+1/(n\max\{p,q\})\) for unbuffered fixed truncations; all \(p,q\) for buffered or maximal-truncation testing.
- Searches done: OpenAlex citing P085 (22; 2023–2026 items opened); OpenAlex full text "local Tb theorem" (65); zbMATH "local Tb theorem" (56); WebSearch (unbuffered local Tb / Hofmann / full range); 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=controlling \(Tb_Q\) near \(\partial Q\) without the buffer and without maximal truncations; suggested angle=improve the Cotlar-type inequality of MMT18.
- 2026-12-21: status unchanged (PARTIALLY SOLVED), but **solved for \(d=1\) and \(d=2\) by this project (verified; sheet N049, `targets/local-tb-unbuffered/AUDIT.md`).** Unbuffered accretive systems (kernel bounded qualitatively, as in P085) suffice for all \(p,q\in(1,\infty)\) if \(d\le2\), and for \(1/p+1/q\le d/(d-1)\) if \(d\ge3\). A cut-off that is constant where \(b_Q\) is concentrated makes the test functions buffered; then Theorem 2.10 of P085 (arXiv version 2) applies. No earlier result in this range was found (searches of 21 December 2026). Open: \(d\ge3\) and \(1/p+1/q>d/(d-1)\).
- 2026-12-22: literature status unchanged; **solved by this project** (verified; sheet N049, `targets/local-tb-unbuffered/AUDIT.md`): for \(d\ge3\) and \(1/p+1/q>d/(d-1)\) the unbuffered theorem is false; there is a counterexample with uniform constants and norms that tend to infinity, and one with a single operator. So the buffer is not needed if \(d\le2\), and for \(d\ge3\) it can be dropped exactly for \(1/p+1/q\le d/(d-1)\). Not covered: the same test functions for all truncations at once (the formulation of the papers of 2018 and 2026 quoted above), antisymmetric kernels.

### P092-Q2 / P104-Q1: Classification of reflectionless measures for the \(s\)-Riesz transform
- Statement: (a) for \(s\notin\mathbb Z\), is every \(\Lambda\)-nice, \(\Lambda\)-good reflectionless measure for \(R^s\) zero? (b) For \(s\in\mathbb Z\), is every AD-regular reflectionless measure equal to \(c\mathcal H^s|_L\)?
- How each formulation differs: none. P092-Q2 (1)/(2) and P104-Q1 (a)/(b) are the same; P104 adds that (b) implies David–Semmes, and (a) implies a \(\mathbb W_p\) bound and ENV-type unboundedness.
- Status: PARTIALLY SOLVED (both IDs). After P092 was posed, \(s\in(0,1)\) and \(s=1\) were settled. The open core is (a) for \(s\in(1,d-1)\setminus\mathbb Z\) and (b) for \(2\le s\le d-1\), even for AD-regular measures and even in codimension 1.
- Evidence:
  - (a), \(s\in(d-1,d)\): Jaye–Nazarov (P092 Prop. 1.3; P104 Prop. 3.3).
  - (a), \(s\in(0,1)\): Prat–Tolsa, Ann. Acad. Sci. Fenn. Math. 40 (2015) 957–968.
  - (b), \(s=1\): Jaye–Nazarov (P091, 2014).
  - (b), partial for all \(n\): Chen–Liu–Liu, arXiv:2609.32179.
- Most recent confirmation of openness: Tolsa ICM 2026, Q4.10 ("Only in the case \(n=1\) is the answer … known"); Chen–Liu–Liu (2026), quoted in P091-Q1; Tolsa arXiv:2512.14534 ("not known … even in the \(n\)-Ahlfors regular case with \(n=d-1\)").
- Best known results now: as listed.
- Searches done: OpenAlex citing P092 (2) and P104 (15); OpenAlex full text "reflectionless measures" (50); arXiv `abs:reflectionless AND abs:Riesz` (4); zbMATH "reflectionless Riesz" (9); WebSearch; 2026-12-06.
- Attack assessment: precision=precise; tractability=low; key difficulty=no rigidity tool for \(1<s<d-1\), or for integer \(s\ge2\); suggested angle=(a) for restricted classes, e.g. measures invariant under a lattice or supported on product sets.
- 2026-12-21: status unchanged (PARTIALLY SOLVED). As for P091-Q1: by Theorem 6.4 and Lemma 3.3 of the preprint that solves P082-Q1, an AD-regular reflectionless measure (integer \(s\)) whose support is flat at infinity is flat. Nothing new for non-integer \(s\).
- 2026-12-22: status unchanged (PARTIALLY SOLVED), but **(b) is solved for \(s=d-1\) by this project (verified; sheet N052, `targets/constant-potential-flat/AUDIT.md`)**, and for every integer \(s\) for measures with one blow-down close to an \(s\)-plane (see the last line of P091-Q1). The open core is now (a) for \(s\in(1,d-1)\setminus\mathbb Z\), for measures without a lower mass bound, and (b) for \(2\le s\le d-2\). Tolsa's Question 4.10 for measures without a lower mass bound is also open, for every \(2\le n\le d-1\).
- 2026-12-22, 03:58 PT: status unchanged. **Part (b), further cases for \(2\le s\le d-2\) by this project** (same records as P091-Q1; sheet N052, Theorem 3). Open: (b) for \(2\le s\le d-2\) in general; (a) as before.
- 2026-12-22, 04:24 PT: status unchanged. **Part (b), further cases for \(2\le s\le d-2\) by this project** (see the last line of P091-Q1; sheet N052, Theorem 4): for \(d\le11\) or \(\min(s,d-s)\le3\) also all supports that are Lipschitz graphs or bi-Lipschitz images of \(\mathbb R^s\). Open: (b) for \(2\le s\le d-2\) in general; (a) as before.
- 2026-12-22, 04:51 PT: status unchanged (PARTIALLY SOLVED). **Part (a) for \(1<s<4/3\), every \(d\ge3\), and for \(4/3\le s<4/3+\eta_d\) with a non-explicit \(\eta_d>0\), by this project** (two hostile audits and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`; sheet N052, Theorem I). For non-integer \(s\in(1,d-1)\) with \(s\le3\), or \(s\ge d-3\), or \(d\le11\): \(\mu(B(x,r))=o(r^t)\) as \(r\to0\) for \(\mu\)-a.e. \(x\) and all \(t<\lceil s\rceil\) (Theorem II). Open: (a) for non-integer \(s\in[4/3+\eta_d,d-1)\), for measures without a lower mass bound; (b) as before.
- 2026-12-22, 04:51 PT: status unchanged. **Part (b), addition by this project** (see the last line of P091-Q1; sheet N052, Theorem 4(ii)): for \(d\le11\) or \(\min(s,d-s)\le3\) the singular set of a measure that is not flat has Hausdorff dimension larger than \(s-1\) in every ball centred on it. Open: (b) for \(2\le s\le d-2\) in general.
- 2026-12-22, 05:38 PT: status unchanged. **Part (a), addition by this project** (hostile audit and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`, part 2; sheet N052, Theorem III): for the non-integer \(s\) of Theorem II and \(k=\lceil s\rceil\), the measures \(r^{-k}\mu(x+r\,\cdot)\) approach the set of multiples of \(\mathcal H^k\) on \(k\)-planes as \(r\to0\), for \(\mu\)-a.e. \(x\), with a square function bound. Open: as before.
- 2026-12-22, 09:11 PT: status unchanged. **Part (b), addition by this project** (see the last line of P091-Q1; sheet N052, Theorem 5): flatness for all \(2\le s\le d-2\) if \(\mathcal H^s\) on the support is a stationary varifold, if the support is a locally finite union of convex polyhedra, or a closed \(C^2\) submanifold with mean curvature in \(L^s\); conical measures for more pairs. Open: (b) for \(2\le s\le d-2\) in general; (a) as before.

### P111-Q2: Full description of reflectionless measures for \(R^s\), \(s\in(d-1,d)\), without the growth condition
- Statement: classify all diffuse measures with restricted growth at infinity (\(\int_{|x|\ge1}|x|^{-s-1}d\mu<\infty\)) that are reflectionless for \(R^s\), \(s\in(d-1,d)\). JNRT list as examples (not as a conjectured complete list) \(m_d\), \(\mathcal H^{d-1}|_L\), and \(\sum_j\mathcal H^{d-1}|_{L+jv}\), and call a full description an open problem. (Correction of 2026-12-08: an earlier version of this block called this list "conjectural"; the project's target `targets/reflectionless-products/` shows that the reflectionless measures are much richer — two-weight lattices, non-equally-spaced periodic families, no finite list even among product measures.)
- Status: STILL OPEN.
- Evidence: only measures with \(s\)-growth are classified (they are zero, by Jaye–Nazarov). None of the 14 citing works of P111 addresses the classification.
- Most recent confirmation of openness: JNRT (Mem. AMS 2020): "If one could provide a full description of the reflectionless measures associated to the \(s\)-Riesz transform, then it is likely that a much more straightforward proof of Theorem 4.1 could be found. This, however, remains an interesting open problem."
- Best known results now: the examples above; nonexistence under \(s\)-growth.
- Searches done: OpenAlex citing P111 (14); WebSearch "classification reflectionless measures s-Riesz transform d-1<s<d periodic parallel hyperplanes …"; 2026-12-06.
- Attack assessment: precision=semi (the list is only conjectural); tractability=low in general, medium for a sub-case; key difficulty=a free-boundary problem for \(\alpha\)-harmonic potentials, \(\alpha=d-s+1\in(1,2)\), with \(\nabla u\) constant on the support; suggested angle=classify measures invariant under \(d-1\) translations, \(\mathcal H^{d-1}|_{\mathbb R^{d-1}}\times\nu\), which reduces to a 1D problem for \(\nu\).
- 2026-12-22, 12:39 PT: status unchanged. **Additions by this project** (sheet N060): measures invariant under \(d-1\) translations reduce to one dimension; atoms isolated, non-atomic part absolutely continuous, full support forces a multiple of \(m_d\) (items (1)–(29)); new: for infinite locally finite families of parallel hyperplanes in a half-space, with one constant weight on each, the weights are arbitrary with infinite sum and determine the positions up to a translation and a dilation; with equal weights there are exactly three locally finite families up to similarity (one hyperplane, equally spaced, one infinite on one side only); every mass structure occurs on a half-line (items (30)–(32)). Related, does not treat the question: Georgakopoulos–Kolountzakis, Proc. AMS 145 (2017), and two preprints of 2026 (arXiv:2610.06944; Zenodo 24794508) on equal particles with summable forces.
- 2026-12-29, 16:38 PT: status unchanged (STILL OPEN). **Measures with a continuous field, by this project** (hostile audit and blind reconstruction VALID, with "locally finite" in place of "nice"; `targets/riesz-reflectionless-additions/AUDIT.md`, Part C; sheet N060, item (33)): let \(\mu\ne0\) be reflectionless with a continuous field \(F\). If \(F\) is bounded, then \(\mu=c\,m_d\). If \(F\) satisfies a growth condition for the \((d+1-s)\)-stable process, or if \(\mu\) is homogeneous, then \(\mu\) is \(c\,m_d\) or the image of \(c\,(x_d)_+^{(s-d+1)/2}dm_d\) under a rigid motion. Credit for the mechanism: Bogdan–Kulczycki–Kwaśnicki (boundary Harnack principle), Caffarelli–Ros-Oton–Serra and Caffarelli–Salsa–Silvestre (obstacle problems). Open: everything with a discontinuous field that is not a product, and an explicit full description.

### P104-Q3: Growth at infinity of nonzero reflectionless measures for \(R^s\), \(1<s<d-1\)
- Statement: for \(d\ge3\), \(1<s<d-1\) and a nonzero \(\Lambda\)-nice reflectionless measure \(\mu\) for \(R^s\), is \(\mu(B(0,R))\ge R^{s/2+\varepsilon}\) for some \(\varepsilon>0\) and all large \(R\)? Ideally \(\mu(B(0,R))\gtrsim R^s\).
- Status: STILL OPEN.
- Evidence: Jaye–Nazarov II (JEMS 2019, arXiv:1507.08329), §10 and Question 10.4: "The growth of a reflectionless measure at infinity is something we do not yet understand particularly well". There are only "elementary remarks":
  - Lemma 10.1: under uniform diffuseness at infinity and \(\int(1+|x|)^{-s}d\mu<\infty\), the reflectionless identity extends to all test functions;
  - nonzero reflectionless measures have infinite energy \(\iint|x-y|^{1-s}d\mu\,d\mu=\infty\).
  - None of the 15 citing works of P104 addresses Question 10.4.
- Most recent confirmation of openness: JN II (2019, quoted). I found no later mention (WebSearch and OpenAlex, 2026-12-06).
- Best known results now: no power lower bound valid for all large \(R\) is known.
- Searches done: OpenAlex citing P104 (15); WebSearch "reflectionless measure s-Riesz transform growth at infinity mu(B(0,R)) R^{s/2} lower bound Jaye Nazarov" (5 results, all JN papers); 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=large-scale cancellation for measures whose mass is sparse at large scales; suggested angle=make the Lemma 10.1 argument quantitative (test the reflectionless identity with \(\psi(\cdot/R)\) along doubling radii) and see what growth exponent it forces.
- 2026-12-22, 04:51 PT: status unchanged (STILL OPEN). **Positive answer for \(1<s<(1+\sqrt{97})/6\), for \(2<s<(1+\sqrt{17})/2\) and, if \(d\le11\), for \(3<s<(5+\sqrt{217})/6\), by this project** (two hostile audits and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`; sheet N055). For non-integer \(s\), \(k=\lceil s\rceil\), with \(s\le3\), or \(s\ge d-3\), or \(d\le11\): \(R^{-g}\mu(B(0,R))\to\infty\) if \(g<2k/(3s+3-2k)\), and \(\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty\) if \(g<2k/3\), which exceeds \(s/2\). Open: all large \(R\) for the other \(s\); integer \(s\); the strong form.
- 2026-12-22, 05:38 PT: status unchanged. **The exponent \(2k/3\) itself, by this project** (hostile audit and blind reconstruction VALID; `targets/reflectionless-square-function/AUDIT.md`, part 2; sheet N055): \(\limsup_{R\to\infty}R^{-2k/3}\mu(B(0,R))=\infty\) for the same \(s\), \(k=\lceil s\rceil\). Question 10.4 asks for all large \(R\) and is not affected.
- 2026-12-29, 16:38 PT: status unchanged (STILL OPEN). **Larger exponents along a sequence of radii, integers included, by this project** (hostile audit and blind reconstruction VALID; `targets/riesz-reflectionless-additions/AUDIT.md`, Part B; sheet N055): for \(1<s<d-1\) and nonzero nice reflectionless \(\mu\), \(\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty\) for every \(g<s-1\) if \(s\le5\) or \(s\ge d-3\) or \(d\le19\), every \(g<4+\varepsilon\) with some \(\varepsilon=\varepsilon(d,s)>0\) if \(s>5\), every \(g<(s+1)/2\) if \(s\ge\max(3,d-7)\). The positivity behind it is due to S. Eilertsen, J. Funct. Anal. 185 (2001), in the limiting case, and so is the diagonalization of the form. The bound \(R^{s/2+\varepsilon}\) along a sequence of radii holds for \(2<s\le8\), and for all \(s>2\) if \(d\le22\); it is now open only for \(s=2\) (\(d\ge4\)) and, if \(d\ge23\), for a part of the range \(8<s<d-7\) (range corrected after the second paper audit; `paper/reflectionless-growth`, version 3, final). Question 10.4 asks for all large \(R\) and is not affected.

### P097-Q2: Measures in \(\mathbb C\) whose principal-value Cauchy transform vanishes a.e. on the measure
- Statement: describe all finite complex measures \(\nu\) on \(\mathbb C\) with \(\lim_{\varepsilon\to0}\int_{|z-\xi|>\varepsilon}\frac{d\nu(\xi)}{z-\xi}=0\) for \(|\nu|\)-a.e. \(z\). In particular, must a positive such \(\nu\) be \(0\)? (This sub-question is answered negatively, see Evidence; the characterization is open.)
- Status: STILL OPEN.
- Evidence: Tolsa–Verdera, "May the Cauchy transform of a non-trivial finite measure vanish on the support of the measure?" (Ann. Acad. Sci. Fenn. Math. 2006), pose the question and treat measures with linear growth. Melnikov–Poltoratski–Volberg (Publ. Mat. 2008) prove uniqueness theorems under extra hypotheses. Nothing later found; Tolsa ICM 2026 does not mention it. The positive-measure sub-question is answered negatively: the arcsine measure \(d\mu=\pi^{-1}(1-x^2)^{-1/2}\chi_{[-1,1]}(x)\,dx\) (harmonic measure of \([-1,1]\) with pole at infinity) is a nonzero positive measure with vanishing principal-value Cauchy transform on its support. Jaye–Nazarov II (P104, arXiv:1507.08329), Remark 10.3: "We recall from [MPV] that this measure has the property that the principal value of the one dimensional Riesz transform of \(\mu\) is equal to zero on \(\operatorname{supp}(\mu)\)." Here [MPV] is Melnikov–Poltoratski–Volberg, "Uniqueness theorems for Cauchy integrals", Publ. Mat. 52 (2008), no. 2, 289–314, arXiv:0704.0621.
- Most recent confirmation of openness: the catalogue source (JN I = P097, J. Anal. Math. 2018) is the latest statement found.
- Best known results now: partial results under linear growth (Tolsa–Verdera) and uniqueness theorems under extra hypotheses (Melnikov–Poltoratski–Volberg). Nonzero positive examples exist (the arcsine measure, MPV 2008), so what is open is the characterization.
- Searches done: OpenAlex citing P097 (11+4); WebSearch (Cauchy transform vanishing on support / principal value / finite measure); 2026-12-06.
- Attack assessment: precision=vague as a classification (the positive-measure sub-question is answered negatively by the arcsine measure); tractability=low; key difficulty=no growth control; suggested angle=positive measures without growth, via Tolsa's Cotlar-type inequality.
- 2026-12-22, 06:25 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and blind reconstruction VALID; sheet N054, `targets/pv-cauchy-measures-2/AUDIT.md`; partial): every solution, positive or complex, is a sum of point masses and of a measure \(g\,\mathcal H^1\) on countably many rectifiable curves, and a Borel set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. This contains the result of 21 December for positive measures (`targets/cauchy-pv-zero-density/AUDIT.md`). Open: a description of all weights \(g\) on a given rectifiable set, and of the sets that carry positive solutions.
- 2026-12-22, 09:16 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and two blind reconstructions VALID; sheet N054, `targets/pv-cauchy-measures-3/AUDIT.md`; partial): a complex measure without atoms has this property if and only if it is a limit in total variation of explicit ones, with \(\mathcal C\nu=P\prod_i((z-a_i)(z-b_i))^{-1/2}\) on finitely many disjoint arcs; a positive measure without atoms if and only if it is such a limit of positive explicit ones after small Lipschitz motions of the plane. On a line the positive measures without atoms with this property are described completely, which answers the Question of Melnikov, Poltoratski and Volberg (2008, p. 306) on comb-like domains. Open: which rectifiable sets carry positive measures with this property; a characterization of the measures with atoms. (This replaces the list of open points in the preceding line.)
- 2026-12-22, 13:41 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and blind reconstruction VALID; sheet N054, `targets/pv-cauchy-measures-4/AUDIT.md`; partial): there is no Borel criterion for the sets that carry non-zero positive measures without atoms with this property: the compact sets that carry one form a complete analytic family, even among the sets of finite length on countably many concentric circles. Every short circular arc, which alone carries no such measure, becomes the carrier of one after adding countably many arcs of arbitrarily small total length. Pull-backs of such measures with compact support from the line under non-constant polynomials have the property. Open: the measures with atoms; a description of the positive measures off a line beyond approximation; explicit answers for special classes of sets (smooth arcs, finite unions of arcs, subsets of real-algebraic curves). (This replaces the list of open points in the preceding line.)
- 2026-12-29 (14:54 PT): literature status unchanged (STILL OPEN). Literature on solutions with atoms (point vortices and vortex sheets at rest): K. A. O'Neil, Trans. AMS 302 (1987), 383–425, Lemma 1.2.1 (necessary: $\sum_{i<j}m_im_j=0$) and Theorem 5.1.1 (exactly $(n-2)!$ solutions up to similarity for generic masses with this condition); masses $\pm1$: Adler–Moser polynomials (Burchnall–Chaundy 1930, Bartman 1984), masses $-1,2$: Loutsenko polynomials (J. Phys. A 37 (2004), 1309–1321), complete lists in these two cases (survey: Loutsenko–Yermolayeva, arXiv:2403.07537, Sections 2 and 3); atoms with sheets: O'Neil, Regul. Chaotic Dyn. 23 (2018), 519–529 (abstract read). Infinitely many atoms and a description for general masses: nothing found.
- 2026-12-29, 16:38 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit and blind reconstruction VALID; `targets/riesz-reflectionless-additions/AUDIT.md`, Part D; sheet N054, part (F); partial): if \(\nu\) has the masses \(m_j\) at the points \(z_j\), \(C(\nu)\) exists \(|\nu|\)-a.e. and \(C_*\nu\in L^1(|\nu|)\), then \(C(\nu)=0\) \(|\nu|\)-a.e. if and only if \((\mathcal C\nu)^2=\sum_jm_j^2(z-z_j)^{-2}\) a.e.; then \(\nu(\mathbb C)^2=\sum_jm_j^2\), and a positive solution of this kind is \(0\) or a point mass. The proof is that of Melnikov–Poltoratski–Volberg, arXiv:0704.0621, Theorem 2.2, with one more term. Open: solutions with atoms for which \(C_*\nu\) is not integrable.

### P094-Q1: An AD-regular purely unrectifiable measure with bounded \(\bar z/z^2\) singular integral?
- Statement: is there a 1-dimensional AD-regular measure on \(\mathbb C\) with purely unrectifiable support for which the operator with kernel \(\bar z/z^2\) is \(L^2(\mu)\)-bounded (equivalently \(\|T_\mu1\|_{L^\infty(\mathbb C\setminus\operatorname{supp}\mu)}<\infty\))?
- Status: STILL OPEN.
- Evidence:
  - Jaye–Nazarov's example (P094) is not AD-regular.
  - Rectifiability results for \(k_t=(\Re z)^3/|z|^4+t\Re z/|z|^2\):
    - \(t\in(-\infty,-2]\cup(0,\infty)\): Chunaev, JGA 2017, doi 10.1007/s12220-017-9780-9;
    - \(t\in(-2,-\sqrt2)\): Chunaev–Mateu–Tolsa, J. Anal. Math. 2019, doi 10.1007/s11854-019-0043-5;
    - \(t\in(-t_0,0)\): Chunaev–Mateu–Tolsa, Math. Z. 294 (2020), no. 3–4, 1283–1340 (online 2019), doi 10.1007/s00209-019-02332-7, arXiv:1803.02854, including AD-regular \(\Rightarrow\) uniform rectifiability.
  - \(\Re(\bar z/z^2)=4k_{-3/4}\) lies in the unresolved window \([-\sqrt2,-t_0]\).
  - Huovinen (PAMS 2001) has an AD-regular example for \(t=-1\). Chunaev–Mateu–Tolsa (arXiv:1607.07663) describe it as follows: "there exists an AD-regular purely unrectifiable set \(E\) with \(0<\mathcal H^1(E)<\infty\) such that the operator \(T_{K_t}\) with \(t=-1\) is \(L^2(\mathcal H^1\lfloor E)\)-bounded".
  - Chunaev–Mateu–Tolsa 2018 list exactly two counterexamples: "\(t=-1\) or \(t=-\tfrac34\Rightarrow\exists\) purely unrectifiable \(E\)" (Huovinen and Jaye–Nazarov).
  - Later analogues (Mateu–Prat 2021; Jaye–Vempati 2024) are not AD-regular or concern even kernels.
- Most recent confirmation of openness: Mattila (CUP 2023) on the Jaye–Nazarov set: "This set is not AD-regular". No AD-regular example appears among the 16 citing works (through 2026).
- Best known results now: AD-regular counterexample only for \(t=-1\); non-AD-regular for \(\bar z/z^2\).
- Searches done: OpenAlex citing P094 (16); arXiv `au:Chunaev` (17), `au:Chunaev AND abs:rectifiability` (3), `au:Mateu AND au:Prat` (11), `abs:"purely unrectifiable" AND abs:"singular integral"` (3), `ti:"Even singular integral operators"` (3), `ti:"Huovinen transform"` (1); zbMATH "purely unrectifiable singular integral bounded" (9); sources of 1803.02854, 1607.07663, 2210.09522 and 2112.00540 grepped; 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=the disc trick behind P094 gives zero lower density, so an AD-regular example needs a 1-dimensional reflectionless template; suggested angle=use the 3-fold symmetry of \(e^{-3i\theta}/r\) (Huovinen-style cancellation from lines at \(120^\circ\)) to build a 1-dimensional self-similar set, or prove AD-regular rigidity for this one kernel.
- 2026-12-22, 03:36 PT: literature status unchanged (STILL OPEN). **Result of this project** (hostile audit, blind reconstruction; sheet N053, `targets/ad-regular-zbar-kernel-2/AUDIT.md`; partial): if \(T_K\), \(K=\bar z/z^2\), is bounded on \(L^2(\mu)\) for an AD-regular \(\mu\) that is not uniformly rectifiable, then some blow-up limit of \(\mu\) is reflectionless with a constant density \(h\) (\(h=\theta^2e^{-4i\alpha}\) on smooth arcs) and is neither contained in a line nor piecewise \(C^1\). So Huovinen's set is no example for this kernel; no self-similar and no uniformly separated Moran set is one either (`targets/ad-regular-zbar-kernel/AUDIT.md`). The "1-dimensional reflectionless template" of the previous line exists: the circles \(|z|=((3-\sqrt5)/2)^i\), \(i\ge0\), with arc length are AD-regular and have vanishing principal value; but they are rectifiable. Open: whether a blow-up limit as above exists; if not, the answer is no. Remark on the evidence above: Huovinen proves principal values a.e. on his set and \(L^2\)-boundedness on a subset of positive length (Theorem 3.1, Corollary 3.8); later papers quote it for the whole set. Searches of 22 December 2026: nothing new on this kernel.
- 2026-12-22, 13:38 PT: literature status unchanged (STILL OPEN). **Stronger result of this project** (hostile audit, blind reconstruction; sheet N053, `targets/ad-regular-zbar-kernel-3/AUDIT.md`; partial): if \(T_K\) is bounded on \(L^2(\mu)\) for an AD-regular \(\mu\) that is not uniformly rectifiable, then some blow-up limit \(\nu\) of \(\mu\) is uniformly non-flat (for some \(c>0\), all \(x\in\operatorname{supp}\nu\), \(r>0\) and all lines \(L\), some point of \(\operatorname{supp}\nu\cap B(x,r)\) has distance \(\ge cr\) from \(L\)) and has constant densities of all orders: \(\bar\partial(tue^{tC})+\partial e^{tC}=t\gamma(t)\bar\partial e^{tC}\), \(C=\frac1z*\nu\), \(u=K*\nu-\lambda\), with an entire function \(\gamma\) of exponential type that is not constant. So no AD-regular purely unrectifiable set with a nearly flat piece in every disc, at a comparable scale, is an example. Open: whether such a \(\nu\) exists; if not, the answer is no. Searches of 22 December 2026 (arXiv, works citing the source and its follow-ups, web): nothing new on this kernel.

### P108-Q2: Does boundedness of all homogeneous odd CZOs imply the Wolff energy bound?
- Statement: for \(s\notin\mathbb Z\) and non-atomic \(\mu\), suppose every operator with kernel \(\Omega(x/|x|)|x|^{-s}\) (\(\Omega\) odd, \(\|\Omega\|_{C^1}\le1\)) is uniformly \(L^2(\mu)\)-bounded. Does \(\mathcal W_2(\mu,Q)\le C\mu(Q)\) follow? Only \(s\in(1,d-1)\), \(d\ge3\), is open.
- Status: STILL OPEN.
- Evidence:
  - Jaye–Nazarov (arXiv:1604.02014) prove the statement for all smooth odd kernels, using non-homogeneous, scale-localized kernels with random signs. They write: "An interesting intermediate problem would be to show that the \(L^2(\mu)\) boundedness of all homogeneous CZOs is enough to conclude that (1.2) holds."
  - JNT 2018 (P110) show that a different intermediate class suffices: Mattila–Preiss kernels \(x\psi(|x|)/|x|^{s+1}\). Its only overlap with the homogeneous class is the Riesz kernel.
  - For \(s\in(0,1)\cup(d-1,d)\) the Riesz kernel alone suffices (MPV, JNRT).
  - A web-search summary wrongly called this solved; the Jaye–Nazarov theorem uses non-homogeneous kernels.
- Most recent confirmation of openness: Jaye–Nazarov (arXiv:1604.02014, quoted). The only citing work in OpenAlex (Hoffman–Jaye 2025) does not address it.
- Best known results now: all odd CZOs, Mattila–Preiss kernels, or Riesz for \(s\in(0,1)\cup(d-1,d)\).
- Searches done: OpenAlex citing P108 (1); OpenAlex full text "homogeneous Calderón-Zygmund operators" (41, none relevant); WebSearch "homogeneous odd Calderon-Zygmund kernels Omega(x/|x|)/|x|^s bounded L2(mu) implies Wolff energy …"; 2026-12-06.
- Attack assessment: precision=precise; tractability=medium; key difficulty=classifying \(s\)-growth measures that are reflectionless for every odd homogeneous kernel (blow-up limits); suggested angle=such measures have, around each support point, an even \(|x-y|^{-s}\)-weighted angular distribution (all odd spherical harmonics vanish); combine this with Vihtilä-type tangent-measure arguments to force \(\mu=0\).
- 2026-12-22, 00:09 PT: literature status unchanged (STILL OPEN). **Result of this project** (same records as P053-Q1): yes in the range of P053-Q1; the Riesz kernels alone suffice. Open: \(d\ge12\), \(s_d<s<d-s_d\).
- 2026-12-22, 04:38 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as P053-Q1): yes in the range of the last line of P053-Q1; the Riesz kernels alone suffice. Open: \(d\ge51\), \(s>13\), \(d-s>3\) (some of these pairs are also settled).
- 2026-12-22, 06:50 PT: literature status unchanged (STILL OPEN). **Larger range by this project** (same records as the last line of P053-Q1): yes for all non-integer \(s\in(1,d-1)\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(d-s\le13\) (and for some further pairs); the Riesz kernels alone suffice. Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled).
- 2026-12-22, 09:05 PT: literature status unchanged (STILL OPEN; an independent priority check of the same day, `catalog/recheck/priority_check_1222.md`, Section 2, found no earlier proof). **SOLVED by this project: yes for every \(d\) and every non-integer \(s\in(1,d)\)** (hostile audit and blind reconstruction VALID; sheet N056, `targets/homogeneous-kernels-all-pairs/AUDIT.md`): if all operators with odd homogeneous kernels of degree \(-s\) are bounded on \(L^2(\mu)\), \(\mu\) non-atomic, then \(\mathcal W_2(\mu,Q)\le C\mu(Q)\) for all cubes; finitely many kernels \(Y(x/|x|)|x|^{-s}\), \(Y\) spherical harmonics of odd degree at most \(D(d,s)\), suffice, each with its own constant; the converse is known (Mateu–Prat–Verdera 2005; Jaye–Nazarov 2016). Proof: the positive three-point form of order 3 times a power of the area of the triangle; its sum over the vertices is expanded in homogeneous kernels, and the tail is a small multiple of the Wolff energy. The Riesz transform alone is not decided by this for the pairs that are open in P053-Q1.

### P108-Q3: Integer-dimensional analogue: is the Girela-Sarrión \(\beta\)-condition necessary?
- Statement: for integer \(1\le n<d\), characterize the non-atomic measures with polynomial growth (not necessarily AD-regular) for which all odd \(n\)-dimensional CZOs are \(L^2(\mu)\)-bounded. In particular, is Girela-Sarrión's sufficient condition necessary?
- Status: SOLVED.
- Evidence: Jaye–Nazarov–Tolsa, "The measures with an associated square function operator bounded in \(L^2\)", Adv. Math. 339 (2018) 60–112, doi 10.1016/j.aim.2018.09.025, arXiv:1612.04754 (= P110), Theorem 1.3 (`equivalences`). For non-atomic \(\mu\) the following are equivalent:
  - (i) all CZOs with smooth odd \(s\)-dimensional kernels are bounded;
  - (ii) all Mattila–Preiss CZOs are bounded;
  - (iii) the square function \(\mathcal S_\mu\) is bounded;
  - (iv) for \(s\in\mathbb Z\): growth plus the Jones energy condition \(\mathcal J(\mu,Q)\le C\mu(Q)\).
  - The P110 source (lines about 221–235) states that Girela-Sarrión "succeeded in proving the sufficiency of the Jones energy condition", so (iv) is his condition and it is also necessary. Mattila (CUP 2023) confirms this reading of JNT18.
- Most recent confirmation of openness: n/a.
- Best known results now: complete characterization.
- Searches done: P110 source grep (`/workspace/data/src/P110/main.tex`); Mattila survey grep; OpenAlex citing P108 (1) and P110 (9); 2026-12-06.
- Attack assessment: precision=precise; tractability=n/a (closed).

### P110-Q3: Direct proof of the implications between square-function and SIO boundedness
- Statement: give a direct, non-geometric proof of (iii)\(\Rightarrow\)(ii) or (ii)\(\Rightarrow\)(i) in JNT's Theorem 1.3 that avoids the energy characterization (iv).
- Status: UNCLEAR (methodological; no direct proof found, and no source can confirm openness).
- Evidence: none of the 9 citing works of P110 gives such a proof; Mattila (CUP 2023) presents the implications only through JNT.
- Most recent confirmation of openness: n/a (vague question).
- Best known results now: the equivalences, proved via (iv).
- Searches done: OpenAlex citing P110 (9); Mattila survey grep; 2026-12-06.
- Attack assessment: precision=vague; tractability=low; key difficulty=(ii)\(\Rightarrow\)(i) must produce arbitrary angular dependence from radial-direction kernels; suggested angle=none.
- 2026-12-22, 03:42 PT: literature status unchanged (UNCLEAR, question of method). **Answered for \(0<s\le1\) by this project** (hostile audit and blind reconstruction VALID; sheet N058, `targets/square-function-sio-direct/AUDIT.md`): direct proofs of (iii)\(\Rightarrow\)(i) and of (ii)\(\Rightarrow\)(i) in every dimension, by Plancherel's theorem in \(\log|x-y|\) and symmetrization over triples. For \(s<1\) the comparison passes through the density of the Wolff energy, so it also proves (iii)\(\Rightarrow\)(iv). Known before without the energies: (ii)\(\Rightarrow\)(i) for \(s=1\), \(d=2\) (Tolsa, Publ. Mat. 48 (2004), corona decomposition). Second search of the literature, also through the works that cite seven related papers: no direct proof. Open: \(1<s<d\).
- 2026-12-22, 06:37 PT: literature status unchanged (UNCLEAR, question of method). **Now answered by this project for every \(s\in(0,d)\) if \(d\le50\), and in every dimension for \(s\le13\) and for \(s\ge d-3\)** (two hostile audits and an independent reconstruction VALID; sheet N058, `targets/square-function-sio-direct/AUDIT.md`, Part 2): for these pairs the square function, and the \(s\)-Riesz transform alone, bound all singular integrals with smooth odd kernels, without the energies (iv), planes or compactness. Known before for the Riesz transform alone: \(s\ge d-1\) (Jaye–Nazarov–Reguera–Tolsa 2020; Dąbrowski–Tolsa, Mem. AMS 321 (2026), no. 1634, Corollary 1.4), through (iv). Third search of the literature: no direct proof. Open: \(d\ge51\), \(s>13\), \(d-s>3\), except for some settled pairs.
- 2026-12-22, 06:50 PT: literature status unchanged (UNCLEAR, question of method). **Larger range by this project** (hostile audit and blind reconstruction VALID; `targets/square-function-sio-direct/AUDIT.md`, Part 3, duality \(s\leftrightarrow d-s\)): answered for every \(s\in(0,d)\) if \(d\le51\), and in every dimension for \(s\le13\) and for \(s\ge d-13\) (and for some further pairs). Open: \(d\ge52\), \(s>13\), \(d-s>13\) (some of these pairs are also settled).
- 2026-12-22, 07:27 PT: literature status, our status (partial) and the open range unchanged. New proof of a known theorem by this project (hostile audit and blind reconstruction VALID; sheet N058, Theorem 4; `targets/square-function-sio-direct/AUDIT.md`, Part 4): for every non-integer \(s\in(0,d)\), in every dimension, (iii)\(\Rightarrow\)(iv), the bound of the Wolff energy by the square function, without compactness. The estimate is Theorem 3.1 of the source. The proof goes through (iv), so it does not answer the question.
- 2026-12-22, 09:29 PT: literature status unchanged (UNCLEAR, question of method). **Larger range by this project** (same records as the last line of P053-Q1): answered for every \(s\in(0,d)\) if \(d\le57\) (for integers \(s\) also if \(d\le59\)), and in every dimension for \(s\le14\) and for \(s\ge d-14\) (and for some further pairs). Open: \(d\ge58\), \(s>14\), \(d-s>14\) (some of these pairs are also settled).

### P110-Q4: Structure of \(\varphi\)-symmetric measures
- Statement: \(\mu\) is \(\varphi\)-symmetric if \(\int(x-y)\varphi(|x-y|/t)\,d\mu(y)=0\) for all \(x\in\operatorname{supp}\mu\) and \(t>0\) (smooth non-increasing \(\varphi\equiv1\) on \([0,1)\), supported in \([0,2)\)). Is every such \(\mu\) with \(0\in\operatorname{supp}\mu\) of the form \(\sum_{x\in E}f(x)\mathcal H^k|_{V+x}\)? Here \(V\) is a \(k\)-subspace and \(E\) a uniformly discrete set symmetric about each of its points.
- Status: STILL OPEN.
- Evidence:
  - For classical symmetric measures (\(\varphi=\chi_{[0,1)}\)):
    - the plane: non-discrete symmetric measures are classified (\(c\,m_2\), \(c\mathcal H^1|_L\), or countable sums over parallel lines) (Mattila; Mattila survey);
    - discrete planar measures and \(\mathbb R^n\): only the AD-regular case is known (flat).
  - Smooth "reflectionless for all odd \(\varphi\)" measures are classified in P108.
  - Villa, Rev. Mat. Iberoam. 37 (2021) 1669–1715: \(\Omega\)-symmetric measures for \(\Omega\) near the identity, planar AD-regular case.
  - No paper addresses P110's single-\(\varphi\) expectation.
- Most recent confirmation of openness: Mattila (arXiv:2112.00540; CUP 2023), on symmetric measures in \(\mathbb R^n\): "We could not say very much about them, except that the AD-\(m\)-regular symmetric measures are flat."
- Best known results now: AD-regular \(\Rightarrow\) flat; planar non-discrete classification for \(\chi_{[0,1)}\).
- Searches done: OpenAlex citing P110 (9); zbMATH "symmetric measures Mattila" (6); OpenAlex full text "symmetric measure" (9459, noise); WebSearch "phi-symmetric measures classification Mattila Preiss …"; 2026-12-06.
- Attack assessment: precision=semi ("reasonably non-degenerate \(\varphi\)" is left open, though the fixed class makes it precise); tractability=medium for \(d=1\) and low for \(d\ge2\); key difficulty=discrete configurations (unknown even for \(\chi_{[0,1)}\) in the plane); suggested angle=prove the \(d=1\) classification (Lebesgue, or a lattice with weights symmetric about every point) as a warm-up, then treat \(d=2\) under an upper-density bound.
