# Openness check F: operators and PDE

Date of every search: 2026-12-06. Tools:
- the OpenAlex API (citing works, `fulltext.search`, `search`);
- the arXiv export API;
- the zbMATH Open API;
- MathOverflow (API search);
- the WebSearch tool.

Hit counts are as returned. "?" marks a query that failed because of arXiv rate limiting.

Result: 20 blocks. SOLVED 6, PARTIALLY SOLVED 2, STILL OPEN 11, UNCLEAR 1 (P046-Q2 / P071-Q1 moved from STILL OPEN in the re-check of 2026-12-20).

- 2026-12-22: P046-Q2 / P071-Q1 is now SOLVED (preprint), for periodic data; see the last line of its block. So the 20 blocks are now: SOLVED 7, PARTIALLY SOLVED 2, STILL OPEN 11, UNCLEAR 0.

---

### P039-Q1 / P046-Q1 / P059-Q1: Global regularity or blow-up for supercritical dissipative SQG ($0<\alpha<\frac12$)
- Statement: Take $\theta_t+u\cdot\nabla\theta+(-\Delta)^{\alpha}\theta=0$, $u=\nabla^\perp(-\Delta)^{-1/2}\theta$, on $\mathbb T^2$ or $\mathbb R^2$ with fixed $0<\alpha<\frac12$. Is every solution with smooth data global and smooth, or does some smooth datum blow up in finite time? (P039-Q1 and P059-Q1 also include the endpoint $\alpha=0$. That case is the inviscid problem; see the P046-Q2 / P071-Q1 block.)
- Status: STILL OPEN
- Evidence: No paper proves global regularity for large data at any fixed $\alpha<\frac12$, and none constructs a singularity. Every 2024–2026 paper found treats a special regime or a special class of data; they are listed under "Best known results now".
- Most recent confirmation of openness:
  - A. Kumar, "Asymptotic study of supercritical generalized SQG equations in critical Sobolev spaces", arXiv:2605.13176 (May 2026), abstract: "global regularity remains an outstanding open problem in the supercritical regime".
  - D. Guo, X. Luo, "Norm inflation for the critical SQG equation", arXiv:2512.08816 (IMRN 2026, DOI 10.1093/imrn/rnag108), on the supercritical regime: "Global regularity remains open in general".
  - "Global large, smooth solutions of the 2D surface quasi-geostrophic equations", arXiv:1911.08210v3 (2026 revision): "whether or not classical solutions to the supercritical dissipation SQG equation can develop finite time singularities remains an outstanding open problem".
  - Bulut–Dong, IMRN 2024 (DOI 10.1093/imrn/rnae253, arXiv:2402.19439): "achieving global well-posedness for large initial data remains open".
  - Also listed as open (2026) in an online open-problem database, entry OP-00646.
- Best known results now:
  - $\alpha=\frac12$: global regularity (Kiselev–Nazarov–Volberg 2007; Caffarelli–Vasseur 2010).
  - Logarithmically supercritical dissipation: global regularity (Dabkowski–Kiselev–Vicol, Nonlinearity 2012; Dabkowski–Kiselev–Silvestre–Vicol, Anal. PDE 2014).
  - A data-dependent window (Coti Zelati–Vicol, IUMJ 65 (2016), DOI 10.1512/iumj.2016.65.5807). If $\|\theta_0\|_{L^2}^{\gamma/2}\|\theta_0\|_{\dot H^2}^{1-\gamma/2}\le R$, there is global regularity for every dissipation order $\gamma=2\alpha\in[\gamma_1(R),1)$.
  - Leray–Hopf weak solutions become smooth eventually, for every $\alpha\in(0,\frac12)$ (Silvestre, Ann. IHP AN 2010; Dabkowski, GAFA 2011).
  - The singular set has bounded dimension (Colombo–Haffter, Ann. PDE 2021).
  - Global solutions exist in special cases:
    - small data in critical spaces;
    - small perturbations of large radial data (Bulut–Dong 2024);
    - specially constructed large data (arXiv:1911.08210);
    - large dispersive forcing (Cannone–Miao–Xue, Proc. LMS 2013).
- Searches done (2026-12-06):
  - OpenAlex citing works: P039 (530, titles keyword-filtered), P046 (198), P059 (40).
  - OpenAlex fulltext "supercritical quasi-geostrophic": 171.
  - arXiv `all:"supercritical" AND all:"quasi-geostrophic" AND all:"global regularity"`: 11.
  - arXiv `all:"supercritical SQG"`: 7.
  - zbMATH "supercritical quasi-geostrophic global regularity": 33.
  - MathOverflow "supercritical quasi-geostrophic": 0.
  - WebSearch "supercritical dissipative SQG global regularity large data open problem 2026": 5 links, all saying open.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=no controlled quantity is critical or subcritical when $\alpha<\frac12$ (the $L^\infty$ maximum principle is supercritical); suggested angle=none realistic in 2 days (at most, widen the data-dependent window of Coti Zelati–Vicol).
- 2026-12-22 (06:18 PT): status unchanged, STILL OPEN. Own partial result for the equation **with a force** (`targets/sqg-dissipative-blowup/AUDIT.md`; hostile audit and blind reconstruction, two different proofs, one of them elementary): for all sufficiently small α > 0 (α < 3·10⁻⁷ in the elementary proof) there are solutions of θ_t + u·∇θ + (−Δ)^αθ = f on 𝕋² that are smooth for t < T with ∫₀^T‖∇θ‖_∞dt = ∞, where f is smooth for t < T, continuous up to the time T with values in C^{1,ε}, and arbitrarily small there. Without a force nothing is known for any α ∈ (0,½). References added on the sheet: D. Li, J. Rodrigo, Comm. Math. Phys. 286 (2009), 111–124 (generalized SQG in which radial solutions move); D. Córdoba, L. Martínez-Zoroa, arXiv:2309.08495 (3D Euler with a force in C^{1,1/2−ε}); D. Córdoba, L. Martínez-Zoroa, F. Zheng, Arch. Ration. Mech. Anal. 250 (2026), 38 (hypodissipative Navier–Stokes with a force); arXiv:2608.17192 (forced generalized SQG, SQG itself excluded); P. Constantin, A. Tarfulea, V. Vicol, Comm. Math. Phys. 335 (2015), 93–141 (forced critical SQG); L. Silvestre's manuscript (N169).
- 2026-12-29 (14:54 PT): status unchanged, STILL OPEN. **With a force:** K. Dilker, *Finite-time blow-up for the supercritical dissipative surface quasi-geostrophic equation with a force: a proposed proof*, version 1, 29 December 2026, 03:40 UTC, DOI 10.5281/zenodo.25731838 (unrefereed; produced by automated tools; read twice by one reader of this project, no gap seen), Theorem 1.1: blow-up on $\mathbb R^2$ for every $0<\alpha<\frac14$ with a small force in $L^1(0,T;C^\beta)$, $1-2\alpha<\beta<1$; Remark 9.1: also with a force in $C([0,T];C^{\beta'})$ for $\beta'<1-4\alpha$. Our theorem (22 December 2026) has very small $\alpha$ and a smoother force, in $C([0,T];C^{1,\varepsilon})$ on $\mathbb T^2$; neither contains the other. **Without a force** (no blow-up): D. Córdoba, L. Martínez-Zoroa, Ann. PDE 10 (2024), no. 2, Paper No. 21 (arXiv:2303.07178), Theorem 1.1, rough data with instantaneous loss of regularity; J. Xu, Hexagon 2612.08256 and 2612.08305 (26 December 2026, unrefereed, abstracts read), a condition at a first singular time and partial regularity for $\frac13\le\alpha<\frac12$.
- 2026-12-30 (20:32 PT): status unchanged, STILL OPEN. **Without a force, anisotropic dissipation:** Q. Li, Z. Wen, Z. Ye, *Global regularity for the 2D SQG equation with arbitrarily weak directional fractional dissipation*, arXiv:2612.48055v1 (30 December 2026, unrefereed; statement read, proof not checked by us), Theorem 1.1: for the dissipation μ|∂₁|^{2a} + ν|∂₂|^{2b}, μ, ν > 0, a, b ∈ (0,1), there is a unique global solution for every datum in H²(ℝ²) if max{a, b} > ½. The isotropic supercritical case is not covered. Report: `catalog/recheck/literature_2026_12_31.md`.

### P039-Q2: Sharpness of the KNV double-exponential gradient bound for critical SQG
- Statement: For critical SQG ($\alpha=\frac12$), KNV prove $\|\nabla\theta(t)\|_\infty\le C\|\nabla\theta_0\|_\infty\exp\exp(C\|\theta_0\|_\infty)$. What is the true growth of $G(M)=\sup\{\sup_t\|\nabla\theta(t)\|_\infty/\|\nabla\theta_0\|_\infty:\ \|\theta_0\|_\infty\le M\}$? In particular, is the double exponential sharp?
- Status: PARTIALLY SOLVED
- Evidence:
  - H. Choi, "Global well-posedness of slightly supercritical SQG equations and gradient estimate", Nonlinearity 36 (2023), DOI 10.1088/1361-6544/acc2a6, arXiv:2112.06416.
    - Main Theorem 2 (critical SQG on $\mathbb R^2$, Schwartz data): for every $\gamma>1$, $\|\nabla\theta\|_{L^\infty_{t,x}}\le C_\gamma\|\nabla\theta_0\|_\infty\exp(C_\gamma\|\theta_0\|_\infty^{\gamma})$. So the double exponential is not sharp, at least on $\mathbb R^2$. KNV work on $\mathbb T^2$, and the periodic case of Choi's argument is not written out.
    - Choi remarks: "we do not know how to improve it to $C\exp(C\|\theta_0\|_{L^\infty})$."
  - No lower bound on $G(M)$ beyond the trivial $G(M)\ge1$ was found. The $H^1$ norm-inflation results of Guo–Luo (arXiv:2512.08816) are not lower bounds on $G(M)$.
- Most recent confirmation of openness: Choi 2023 (quoted above). Choi's paper has only 2 citing works in OpenAlex, and neither touches the bound.
- Best known results now: $1\le G(M)\le\exp(C_\gamma M^{\gamma})$ for every $\gamma>1$ on $\mathbb R^2$ (Choi); $G(M)\le\exp\exp(CM)$ on $\mathbb T^2$ (KNV).
- Searches done (2026-12-06):
  - arXiv `all:"critical" AND all:"quasi-geostrophic" AND all:"double exponential"`: 1 (Choi).
  - OpenAlex fulltext "double exponential bound for the gradient": 0.
  - OpenAlex fulltext "critical SQG double exponential": 0.
  - zbMATH "critical quasi-geostrophic gradient exponential bound": 1.
  - OpenAlex citing works of Choi 2023: 2.
  - WebSearch "critical dissipative SQG gradient bound double exponential sharp lower bound Kiselev Nazarov Volberg improved": 5 links (KNV and Choi only).
- Attack assessment: precision=precise for "is the double exponential sharp" (already answered no), semi for "true growth"; tractability in a 2-day intense effort=medium for a lower bound, low for closing the gap; key difficulty=no quantified mechanism for large gradient growth under critical dissipation; suggested angle=heuristic: a hyperbolic saddle of strain $\sim M/\ell$ compresses level sets until dissipation wins at scale $\sim\ell/M$, which suggests $G(M)\gtrsim M$ and possibly polynomial growth; make this rigorous over the short time $O(\ell\log M/M)$, and separately try to remove the restriction $\gamma>1$ in Choi's argument.
- Addition of 2026-12-22 (status unchanged, PARTIALLY SOLVED): upper bound $G(M)\le Ce^{CM}$ known: C. Miao, L. Xue, J. Differential Equations 252 (2012), 792–818, Theorem 1.1 with $\alpha=1$ ($\mathbb R^2$); M. Dabkowski, A. Kiselev, L. Silvestre, V. Vicol, Anal. PDE 7 (2014), 43–72, Section 3 with $m(r)=c/r$ ($\mathbb T^2$, not stated there). Lower bound $G(M)\ge c(M/\log M)^{1/2}$ for large $M$ on both domains: this project, verified, `targets/sqg-gradient-growth-2/AUDIT.md`. That $G\to\infty$ without a rate also follows from the estimates of Guo–Luo (IMRN 2026). Open: the true growth of $G$.
- Addition of 2026-12-22, 13:40 PT (status unchanged, PARTIALLY SOLVED): lower bound of this project improved. For every $\alpha<\frac23$, $G(M)\ge c_\alpha M^\alpha$ for large $M$, on $\mathbb T^2$ and $\mathbb R^2$ (`targets/sqg-gradient-growth-4/AUDIT.md`; before: $c(M/\log M)^{1/2}$). So $c_\alpha M^\alpha\le G(M)\le Ce^{CM}$. Open: the true growth, in particular whether $G$ is bounded by a power of $M$.
- Addition of 2026-12-30, 02:18 PT (status unchanged, PARTIALLY SOLVED): lower bound of this project improved. For every $\alpha<1$, $G(M)\ge c_\alpha M^\alpha$ for large $M$, on $\mathbb T^2$ and $\mathbb R^2$ (`targets/sqg-gradient-growth-7/AUDIT.md`; before: $\alpha<\frac23$). So $c_\alpha M^\alpha\le G(M)\le Ce^{CM}$ for every $\alpha<1$. Hostile audit VALID; blind reconstruction at level 2 (statements of the lemmas known). Open: whether $G$ is bounded by a power of $M$; $G(M)\ge cM$; any exponent above 1. No lower bound with a rate by others was found (four searches of the hostile auditor and two of a paper auditor, 30 December 2026). Paper: `paper/sqg-gradient-growth-2` (version 1.1, final, two independent paper audits).
- Addition of 2026-12-30, 09:37 PT (status unchanged, PARTIALLY SOLVED; no new bound for $G$): on the question whether an exponent above 1 is possible (`targets/sqg-gradient-growth-8/AUDIT.md`; sheet N165, Theorems C–E). (C) Suppose that along a sequence $M\to\infty$ a saddle on a line of oddness has a strain $\ge M^\beta\|\nabla\theta_0\|_\infty$ for about $\log M$ turnover times, and that $\theta/M$ is at least $M^{-o(1)}$ on the fluid in front of it (precise conditions on the sheet). Then $\limsup\log G(M)/\log M\ge1+\beta$. (D) A front whose direction changes only on the length scale of the datum, with no other strong gradient near it, gives at most $CM\log M$. Hostile audit VALID, blind reconstruction PROVED at level 1 for both. (E) For every $\beta<\frac23$ the flow can compress a level line in the direction of its normal at a rate $\ge M^\beta\|\nabla\theta_0\|_\infty$. As far as we know this happens in the example only where $\theta=0$, and there (C) cannot be applied. Hostile audit VALID WITH FIXES (the statement was corrected); blind reconstruction of the corrected statement PROVED at level 2. Open as before: whether $G$ is bounded by a power of $M$; $G(M)\ge cM$; any exponent above 1.
- Addition of 2026-12-30, 11:37 PT (status unchanged, PARTIALLY SOLVED; no new bound for $G$): Theorem E of the sheet N165 now for every $\beta<1$ (before: $\beta<\frac23$). For all large $M$ there are data with $\|\theta_0\|_\infty\le M$ for which either the gradient grows by a factor $\ge M^{1+\beta}$ (not known to occur), or a level line, on a line of oddness where $\theta=0$, is compressed in the direction of its normal at a rate $r\ge M^\beta\|\nabla\theta_0\|_\infty$, in the mean over a segment, during a time $\ge r^{-1}\log M$. Hostile audit VALID WITH FIXES (statement and interpretation); blind reconstruction PROVED at level 1, with a different proof of the main estimate; both use results on the steady flow and on the corner that were checked before. (`targets/sqg-gradient-growth-8/AUDIT_Hplus.md`). Open as before: any exponent above 1.

### P046-Q2 / P071-Q1: Finite-time blow-up for inviscid SQG from smooth data
- Statement: Is there smooth initial data (periodic, or compactly supported with finite energy) for $\theta_t+u\cdot\nabla\theta=0$, $u=\nabla^\perp(-\Delta)^{-1/2}\theta$, whose solution develops a singularity in finite time?
- Status: SOLVED (preprint), for periodic data, since 2026-12-22; see the last line of this block. Earlier: UNCLEAR (re-check of 2026-12-20), before that STILL OPEN
- Claimed solution: L. Silvestre, "Formation of singularities for the surface quasi-geostrophic equation", preliminary version, December 2026, https://math.uchicago.edu/~luis/sqg.pdf (also Hexagon 2612.02082v1, 14 Dec 2026). Theorem 1.1: a C^∞ zero-average datum on 𝕋² whose smooth solution has finite maximal time of existence. Front page: "This article was produced using AI"; §1.3: "I have no intention to submit this paper for publication to a peer-reviewed journal." The Hexagon record says "Primarily AI-generated text", human understanding "some parts". Unrefereed; no independent check found as of 20 Dec 2026. Found by literature re-check batch G (`catalog/recheck/G.md`); PDF and record checked by the coordinator.
- Evidence: No proof of blow-up and no proof of global regularity exists. All 2016–2026 blow-up results concern modified models: patches, half-plane gSQG at other parameters, forced equations, or 1D reductions. They are listed below.
- Most recent confirmation of openness:
  - Chen–Miao–Xie, arXiv:2610.12011 (Oct 2026): "It remains open whether solutions of the inviscid SQG equation with smooth initial data can become singular in finite time."
  - Córdoba–Domínguez–Lucas-Manchón–Martínez-Zoroa, arXiv:2608.17192 (Aug 2026): "For the inviscid SQG equation ($\gamma=0$), and more generally for the range $\gamma\in(-1,1)$, the existence of smooth initial data leading to finite-time blow-up remains one of the central open problems."
  - Constantin–Ignatova–Nguyen, 2026 preprint on global weak solutions with $L^{4/3,2}$ data (posted on Constantin's university homepage): "The finite time blow up problem from smooth and localized initial data remains a challenging open problem."
  - Castro–Faraco–Mengual–Solera, ARMA (2026), DOI 10.1007/s00205-026-02252-x: "Whether the SQG equation develops finite-time singularities remains an outstanding open problem".
  - Also listed as open in an online open-problem database, entry IIS-O-1141.
- Best known results now:
  - Local well-posedness in $H^s$, $s>2$.
  - No blow-up by collapse of a simple hyperbolic saddle (Córdoba 1998).
  - Blow-up for related models:
    - half-plane patches of modified SQG (Kiselev–Ryzhik–Yao–Zlatoš, Ann. Math. 2016);
    - half-plane gSQG solutions, $\alpha\in(0,\frac14]$ in the normalization where SQG is $\alpha=\frac12$ (Zlatoš, arXiv:2305.02427);
    - touching gSQG patches on the plane, $\alpha\in(0,\frac16]$ (Jeon–Zlatoš, arXiv:2509.01687);
    - self-similar gSQG patches forming a corner, $\alpha\in(\frac74,2)$ in the normalization where SQG is $\alpha=1$; the proof is formally verified (Gómez-Serrano–Pasquariello, arXiv:2610.32857);
    - forced gSQG, $\gamma\in(0,1)$, with SQG ($\gamma=0$) excluded; smooth compactly supported data and force $F\in L^1_tH^\kappa$ (arXiv:2608.17192);
    - self-similar blow-up of a 1D reduction of gSQG with infinite energy (Hou–Qin–Sire–Wu, arXiv:2603.11301).
  - Nontrivial global smooth solutions exist (Castro–Córdoba–Gómez-Serrano, Mem. AMS 2020; Castro–Faraco–Mengual–Solera 2026).
- Searches done (2026-12-06):
  - OpenAlex citing works: P046 (198), P071 (44).
  - OpenAlex fulltext "inviscid SQG": 188.
  - arXiv `all:"surface quasi-geostrophic" AND all:"finite time" AND all:blow-up`: 9.
  - arXiv `ti:SQG AND ti:"blow-up"`: 4.
  - zbMATH "surface quasi-geostrophic blow-up": 41.
  - MathOverflow "SQG blow-up": 0.
  - WebSearch "inviscid surface quasi-geostrophic equation finite time blow-up smooth initial data solved 2026": 5 links, all saying open; the only blow-up is for forced gSQG.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=a famous problem (the 2D analogue of 3D Euler blow-up), with no candidate mechanism that survives the nonlocal velocity law; suggested angle=none for a 2-day effort.
- 2026-12-22: UNCLEAR → **SOLVED (preprint)**, for periodic data; the lines above are older. L. Silvestre, "Formation of singularities for the surface quasi-geostrophic equation", preliminary version of 14 Dec 2026 (https://math.uchicago.edu/~luis/sqg.pdf; also Hexagon 2612.02082v1, same text; unrefereed; automated assistance disclosed by the author), Theorem 1.1: there is a zero-average $\theta_0\in C^\infty(\mathbb T^2)$ whose smooth solution has a finite maximal time $T_*$, with $\int_0^{T_*}\|\nabla\theta\|_\infty dt=\infty$; hence $\limsup_{t\uparrow T_*}\|\theta(t)\|_{H^s}=\infty$ for every $s>2$. Complete proof read line by line by two independent readers of this project, no gap (`catalog/recheck/deep_check_N169_A.md`, `catalog/recheck/deep_check_N169_B.md`); the status does not rest on the public formalization. Not covered: compactly supported data on $\mathbb R^2$, claimed in two unrefereed manuscripts that were not checked here (X. Xu, DOI 10.5281/zenodo.25499189, Theorem 1; Z. Wang, DOI 10.5281/zenodo.25514305, Theorem 1.1).

### P071-Q2: Unbounded growth of a high Sobolev norm for SQG
- Statement: Is there smooth initial data for inviscid SQG for which some Sobolev norm $\|\theta(t)\|_{H^s}$ is unbounded on the maximal interval of existence, either by finite-time blow-up or by $\limsup_{t\to\infty}\|\theta(t)\|_{H^s}=\infty$?
- Status: SOLVED in this dichotomy form. A provably global smooth solution with unbounded growth is still not known.
- Evidence:
  - S. He, A. Kiselev, "Small scale creation for solutions of the SQG equation", Duke Math. J. 170 (2021) 1027–1041, DOI 10.1215/00127094-2020-0064, arXiv:1903.07485.
    - Thm 1.1: there is smooth periodic data with $\sup_{t\le T}\|\nabla^2\theta(t)\|_\infty\ge e^{\gamma T}$ for all $T$ while the solution exists. They note that they do not prove global regularity, and that solutions which blow up also satisfy the growth bound.
    - Since $H^s\subset C^2$ for $s>3$, $\|\theta\|_{H^s}$ is unbounded.
  - Drivas–Elgindi–Jeong, "Twisting in Hamiltonian flows and perfect fluids", Invent. Math. 238 (2024) 331–370, arXiv:2305.09582.
    - Thm 3.10 as published: data on $\mathbb T^2$ that are $L^2$-close to $\sin y$ (with some further conditions) either become singular in finite time or satisfy $\|\nabla\theta(t)\|_{L^1}\ge ct$, so every $H^s$ norm with $s\ge1$ is unbounded. Correction (2026-12-22): the published argument uses a general theorem on perturbed Hamiltonians that is false; the authors say so and give a counterexample in arXiv:2305.09582v3 (2 December 2026). Their corrected statement, Theorem A.9 there (not refereed), has the same alternative for suitable smooth data arbitrarily $L^2$-close to $\sin y$, not for all of them.
    - They write: "An open problem is to establish unbounded gradient growth in the SQG equation in finite or infinite time ... infinite growth for higher norms was established recently by He and Kiselev".
- Most recent confirmation of openness: not applicable (solved). The stricter version (a global smooth solution with infinite growth) is implicitly left open by He–Kiselev's remark that they do not prove global regularity, and it is entangled with the blow-up problem.
- Best known results now:
  - Exponential-in-time growth of $\|\nabla^2\theta\|_\infty$ (He–Kiselev) and linear growth of $\|\nabla\theta\|_{L^1}$ (Drivas–Elgindi–Jeong, corrected version), each "unless blow-up". Smooth data with finite-time blow-up exist by a preprint of December 2026 (see P046-Q2).
  - Arbitrarily large but finite growth (Kiselev–Nazarov 2012, the paper P071).
- Searches done (2026-12-06):
  - OpenAlex citing works: P071 (44), He–Kiselev (46).
  - arXiv `all:SQG AND all:"small scale formation"`: 1.
  - arXiv `all:"quasi-geostrophic" AND all:"infinite growth"`: 0.
  - OpenAlex fulltext "unbounded growth of Sobolev norms SQG": 0.
  - zbMATH "SQG small scale creation": 3.
  - WebSearch "SQG infinite in time growth of Sobolev norms smooth solution He Kiselev small scale creation unbounded": 5 links.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low for the residual; key difficulty=the residual requires proving global regularity of a growing solution; suggested angle=none.

### P046-Q3: Uniqueness of rough-data ($L^p$) solutions of the critical fractal Burgers equation
- Statement: Take $u_t=uu_x-(-\Delta)^{1/2}u$ on $\mathbb S^1$ with $u_0\in L^p$, $1<p<\infty$. KNS (Theorem 5.3) construct a solution that is real analytic for $t>0$ and has $u(t)\to u_0$ in $L^p$. Is it unique, and in which class?
- Status: PARTIALLY SOLVED
- Evidence:
  - In the natural class it is unique. Consider solutions that are classical on $(0,T]$ and attain $u_0$ in $L^1$; the KNS solution belongs to this class. Let $w=u-v$ for two such solutions.
    - Then $w_t=(\frac{u+v}{2}w)_x-\Lambda w$.
    - For convex $\eta$, the Kato-type inequality $\int\eta'(w)\Lambda w\ge0$ gives $\|w(t)\|_{L^1}\le\|w(s)\|_{L^1}\to0$ as $s\to0^+$.
    - This is the standard $L^1$-contraction (entropy) argument, not a Gronwall argument, so it avoids the obstruction in KNS Remark 2. I found no paper that states it explicitly for $L^p$ data at critical order.
  - The same follows from the entropy/kinetic theory, since the KNS solution is an entropy solution. The cited works are on $\mathbb R^N$; the periodic adaptation is routine.
    - Alibaud, J. Evol. Equ. 2007: entropy solutions with $L^\infty$ data.
    - Alibaud–Andreianov–Ouédraogo, "Nonlocal dissipation measure and $L^1$ kinetic theory for fractional conservation laws", CPDE 45 (2020), DOI 10.1080/03605302.2020.1768542: well-posedness of kinetic solutions with $L^1$ data, all orders in $(0,2)$.
  - Uniqueness for data in critical spaces, which are strict subspaces of $L^p$:
    - $H^{1/2}$: Dong–Du–Li, IUMJ 58 (2009), DOI 10.1512/iumj.2009.58.3505;
    - $\dot B^{1/p}_{p,1}$: Miao–Wu, J. Differential Equations 2009, arXiv:0805.3465.
  - Non-uniqueness of distributional solutions is known only for dissipation order $\lambda<1$ (Alibaud–Andreianov, Ann. IHP AN 2010, arXiv:0907.3695: "we focus on the range of exponent $\lambda\in(0,1)$").
- Most recent confirmation of openness: for the residual, only KNS 2008 itself ("The uniqueness for such solutions is not known"). No later statement was found.
- Best known results now:
  - Uniqueness holds among entropy/kinetic solutions and among solutions that are classical for $t>0$.
  - Open: unconditional uniqueness among distributional solutions in $C([0,T];L^p)$ at critical order $\lambda=1$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P046 (198), scanned for Burgers.
  - OpenAlex fulltext "critical fractal Burgers": 14.
  - arXiv `all:"fractal Burgers" AND all:uniqueness`: 8.
  - arXiv `all:"critical Burgers" AND all:"fractional"`: 1.
  - zbMATH "fractal Burgers uniqueness": 11.
  - MathOverflow "fractional Burgers equation": 1 (irrelevant).
  - WebSearch "critical fractal Burgers equation L^p initial data uniqueness Kiselev Nazarov Shterenberg resolved": 5 links, none resolving.
  - Checked and irrelevant: Jakubowski–Serafin, Nonlinear Anal. 2023, DOI 10.1016/j.na.2023.113269 ($d\ge2$, order in $(1,2)$).
- Attack assessment: precision=semi (the class is unspecified); tractability in a 2-day intense effort=medium for the residual; key difficulty=a distributional solution with only $C([0,T];L^p)$ regularity need not satisfy entropy inequalities, and at order 1 it is unclear whether the dissipation forces it to; suggested angle=either show every such solution is smooth for $t>0$ (De Giorgi-type regularization for the critical drift-diffusion), then apply the $L^1$ contraction; or adapt the stationary non-entropic shock of Alibaud–Andreianov to $\lambda=1$ to get non-uniqueness.

### P046-Q4: Continuity at $t=0$ in $H^r$, $0<r<\frac12$, for the critical fractal Burgers equation
- Statement: Let $u_0\in H^r(\mathbb S^1)$ be real with mean zero, $0<r<\frac12$ (so $u_0\in L^p$, $p=2/(1-2r)$). Does the KNS solution satisfy $\|u(t)-u_0\|_{H^r}\to0$ as $t\to0^+$?
- Status: STILL OPEN
- Evidence: Nothing addresses it. Continuity at $t=0$ is known in $L^p$ (KNS), in $H^{1/2}$ (Dong–Du–Li 2009) and in $\dot B^{1/p}_{p,1}$ (Miao–Wu 2009). Well-posedness and ill-posedness of fractal Burgers in homogeneous Sobolev spaces (X. Xu, Math. Methods Appl. Sci. 2008, DOI 10.1002/mma.1046) does not cover this question. $H^r$ with $r<\frac12$ is scaling-supercritical.
- Most recent confirmation of openness: only KNS 2008 (the question itself); no later statement found.
- Best known results now: as above. No $H^r$ ($r<\frac12$) continuity or norm-inflation result exists.
- Searches done (2026-12-06):
  - arXiv `all:"fractal Burgers" AND all:"supercritical"`: 2.
  - OpenAlex fulltext "fractal Burgers equation H^s": 0.
  - zbMATH "critical Burgers equation Sobolev initial data continuity": query failed (API error).
  - OpenAlex citing works of P046, shared with P046-Q3.
  - WebSearch "critical Burgers equation fractional dissipation H^s initial data s<1/2 continuity at t=0 supercritical Sobolev": 5 links, none relevant.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=medium; key difficulty=$H^r$ energy estimates do not close, because $\|u(t)\|_\infty\sim t^{-1/p}$ is too large near $t=0$ relative to the dissipation gain; suggested angle=use the scalar structure:
  - translation-$L^1$-contraction, $\|u(\cdot+h,t)-u(\cdot,t)\|_1\le\|u_0(\cdot+h)-u_0\|_1$;
  - the one-sided Oleinik bound $u_x\ge-1/t$ and the maximum principle;
  - a high/low frequency split of $u_0$;
  - alternatively, look for norm inflation driven by many large-amplitude small-scale bumps.

### P044-Q1: The WAT conjecture
- Statement: Let $\varphi$ be a holomorphic self-map of the disc that is not a rotation $z\mapsto\omega z$, $|\omega|=1$ (the identity counts as a rotation and is excluded). Is it true that for every fixed $k\in\mathbb Z$, $\widehat{\varphi^n}(n-k)=\int_{\mathbb T}\varphi^n\bar\zeta^{\,n-k}dm\to0$ as $n\to\infty$, i.e. $C_\varphi$ is weakly asymptotically Toeplitz on $H^2$?
- Status: STILL OPEN
- Evidence: No proof and no counterexample. Since 2013, citing papers concern other spaces (Banach spaces of holomorphic functions, weighted Bergman spaces, Fock spaces, Dirichlet series), weighted operators, or inner projections. A positive answer to P044-Q3 would have implied WAT, but P044-Q3 has a negative answer, so that route is closed.
- Most recent confirmation of openness:
  - F. F. Abi-Khuzam, arXiv:1909.06634 (2019), and "Decay estimates for the arithmetic means of coefficients connected with composition operators", Anal. Math. Phys. (2018), DOI 10.1007/s13324-018-0272-2. The quote concerns the circle case, with $b_{n,n-k}=\int_{\{|\varphi|=1\}}\varphi^n z^{k-n}dm$: "At present, it is not known if (1.1) is true, even when $k=0$."
  - The same was said by B. Shayya, "The WAT conjecture on the torus", PAMS 139 (2011), DOI 10.1090/S0002-9939-2011-10867-0.
- Best known results now:
  - WAT holds in these cases (Nazarov–Shapiro 2007):
    - $\varphi(0)=0$;
    - $C_\varphi$ compact;
    - $|\varphi|<1$ a.e. on $\mathbb T$;
    - $|\varphi|=1$ exactly on an open arc set;
    - $\varphi$ inner with singular set of measure 0.
  - Mean versions:
    - every $C_\varphi$ is MWAT (Nazarov–Shapiro Thm 2.2);
    - $(C,\alpha)$ convergence holds for all $\alpha>0$ (Shapiro, JMAA 333 (2007), DOI 10.1016/j.jmaa.2006.10.054).
  - Quantitative bounds (Shayya 2011):
    - $\sum_n|b_{n,n-k}|^2/n<\infty$;
    - $\frac1N\sum_{n=M}^{M+N}|b_{n,n}|^2\le C/\log(N/\pi)$ for $M\ge1$, $N\ge2$ (as quoted in Abi-Khuzam, arXiv:1909.06634, (1.3)).
  - Quantitative bounds (Abi-Khuzam):
    - $\sum_{m\ne p}|b_{m,m-k}|^2/|m-p|\le\log(16/|\varphi(0)|^4)$ (arXiv:1909.06634, Theorem 1(i), stated on $T^d$ with $\hat f(0)$ in place of $\varphi(0)$);
    - hence, for every fixed $q\ge1$, $\frac1p\sum_{m=M}^{M+p}|b_{m,m-k}|^2\le C'/(\log p\,\log\log p\cdots\log_{q+1}p)$ uniformly in $k$ and $M$.
  - A counterexample would need $\varphi(0)\ne0$, $m(\{|\varphi|=1\})>0$, and a non-Rajchman push-forward of $\zeta^k\mathbf 1_E\,dm$ under $\bar\zeta\varphi$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P044: 21. All titles were scanned; the abstracts of the 2023–2026 ones were read.
  - OpenAlex fulltext: "WAT conjecture" 6, "weakly asymptotically Toeplitz" 19, "strongly asymptotically Toeplitz" 9.
  - arXiv `all:Toeplitzness AND all:composition`: 70.
  - arXiv `all:"asymptotically Toeplitz"`: 11.
  - zbMATH: "WAT conjecture" 2, "asymptotically Toeplitz composition" 16, citing search `ci:1122.47021` 2.
  - MathOverflow "asymptotically Toeplitz composition operator": 0.
  - WebSearch "WAT conjecture Nazarov Shapiro composition operator weakly asymptotically Toeplitz counterexample proof": 5 links; still open.
  - WebSearch "Matache "Problems on Weighted and Unweighted Composition Operators" asymptotically Toeplitz Nazarov Shapiro open": 5 links. This 2018 open-problem survey chapter, DOI 10.1007/978-3-319-70154-7_11, covers asymptotic Toeplitzness; its text was not accessible.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low; key difficulty=a Rajchman-type property for the push-forward of boundary measure under $\bar\zeta\varphi$ on $\{|\varphi|=1\}$, with no handle when $\varphi(0)\ne0$; suggested angle=try a counterexample in which $\varphi|_E$ behaves like a lacunary/Riesz-product map (non-Rajchman), or prove the conjecture for inner $\varphi$ with $\varphi(0)\neq0$ using Aleksandrov–Clark measures.
- 2026-12-22 (03:10 PT): credit on sheet N166. H. Bahajji-El Idrissi, H. El Azhar, Y. Omari, arXiv:2612.32726 (20 December 2026, unrefereed), Theorem 2.4: for an inner Θ that is not of the form λz^m the arithmetic means of M_n² tend to 0, M_n = largest modulus of a Taylor coefficient of Θⁿ. Uniform in the coefficient, but inner functions and means only; read, correct. It neither contains nor follows from the theorem of this project.

### P044-Q2: Characterize the strongly asymptotically Toeplitz composition operators when $\varphi(0)\neq0$
- Statement: Find a necessary and sufficient condition on a holomorphic self-map $\varphi$ of the disc with $\varphi(0)\ne0$ for $C_\varphi$ to be SAT on $H^2$, i.e. $S^{*n}C_\varphi S^n\to A$ strongly (necessarily $A=0$ when $\varphi\ne\mathrm{id}$). For $\varphi(0)=0$ the answer is: SAT iff $|\varphi|<1$ a.e. on $\mathbb T$ (Nazarov–Shapiro Props. 3.1–3.2).
- Status: STILL OPEN
- Evidence:
  - No characterization was found. Everything known goes back to Nazarov–Shapiro:
    - $|\varphi|<1$ a.e. implies SAT;
    - an inner $\varphi\ne\mathrm{id}$ is never SAT;
    - Thm 3.4: if $\varphi$ maps a closed arc continuously into $\mathbb T$, $|\varphi|<1$ a.e. elsewhere and $\|\varphi'\|_\infty<1$, then $C_\varphi$ is SAT.
  - Later work does not characterize SAT for $\varphi(0)\neq0$:
    - Čučković–Nikpour 2013 (adjoints);
    - Duna–Gagne–Gu–Shapiro, JMAA 410 (2014), DOI 10.1016/j.jmaa.2013.08.029 (products with adjoints);
    - Lindström–Miihkinen–Mleczko–Norrbo, Complex Var. Elliptic Equ. 2023, DOI 10.1080/17476933.2023.2196417. They give function-theoretic characterizations only of UAT and MWAT weighted composition operators; the abstract says only "We also investigate strong and weak asymptotic Toeplitzness";
    - Yao, CVEE 2017 (Dirichlet series);
    - Manhas–Zhao 2026 (weighted Bergman spaces);
    - Rada, Rend. Circ. Mat. Palermo 2026 (inner projections).
- Most recent confirmation of openness: there is no explicit restatement after 2013. The 2023 paper above is consistent with SAT being uncharacterized.
- Best known results now: as listed. The sufficient condition $|\varphi|<1$ a.e. is not necessary when $\varphi(0)\neq0$ (Thm 3.4). SAT reduces, given WAT, to $\lim_n\sum_{k\ge n}|\widehat{\varphi^n}(k)|^2=0$.
- Searches done (2026-12-06):
  - The P044-Q1 searches.
  - WebSearch "strongly asymptotically Toeplitz composition operator characterization phi(0) not zero Hardy space": 5 links (Nazarov–Shapiro, Shapiro's survey, Čučković–Le, Matache, lecture notes); no characterization.
  - WebSearch "Rada 2026 "inner projections" Toeplitzness composition operator strongly asymptotically Toeplitz": 5 links; not a characterization.
- Attack assessment: precision=semi (a "characterization" with no candidate criterion); tractability in a 2-day intense effort=low; key difficulty=it contains the fine oscillation behaviour of $\varphi^n$ on $\{|\varphi|=1\}$ behind WAT; suggested angle=first decide SAT for the model class where $|\varphi|=1$ exactly on one arc and $\varphi(0)\ne0$, without the condition $\|\varphi'\|_\infty<1$.

### P044-Q3: Is the adjoint $C_\varphi^*$ strongly asymptotically Toeplitz for every non-rotation $\varphi$?
- Statement: For every holomorphic self-map $\varphi$ of the disc that is not a rotation $z\mapsto\omega z$ with $\omega\neq1$, does $S^{*n}C_\varphi^*S^n$ converge in the strong operator topology on $H^2$?
- Status: SOLVED (negative)
- Evidence:
  - Ž. Čučković, M. Nikpour, "On the Toeplitzness of the adjoint of composition operators", JMAA 408 (2013) 541–546, DOI 10.1016/j.jmaa.2013.06.030, zbMATH 1322.47031. For every disc automorphism $\varphi_\alpha(z)=(\alpha-z)/(1-\bar\alpha z)$ with $\alpha\neq0$ (which is not a rotation), $C^*_{\varphi_\alpha}$ is not SAT.
  - zbMATH review (K. Zhu): "answers in the negative an open question raised by F. Nazarov and J. H. Shapiro".
  - Several-variable version: Čučković–Le, "Toeplitzness of composition operators in several variables", CVEE (2013), arXiv:1308.2214, Thm 1.3.
- Most recent confirmation of openness: not applicable.
- Best known results now: $C_\varphi^*$ is SAT if $|\varphi|<1$ a.e. (Nazarov–Shapiro Prop. 4.1), and if $\varphi(0)=0$ and $\varphi$ is not a rotation (Nazarov–Shapiro Thm 4.2). It is not SAT for non-rotation automorphisms. Residual (not posed in the literature found): which non-automorphic $\varphi$ with $\varphi(0)\neq0$ and $m(\{|\varphi|=1\})>0$ give SAT adjoints.
- Searches done (2026-12-06):
  - OpenAlex citing works of P044 (21), which contain the Čučković–Nikpour paper.
  - zbMATH citing search `ci:1122.47021`: 2 (Čučković–Nikpour among them).
  - WebSearch "adjoint composition operator strongly asymptotically Toeplitz Nazarov Shapiro question answered negative Cuckovic Nikpour": 5 links, confirming.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none (the residual is a vague characterization).

### P060-Q1 / P088-Q1: Is the Lipschitz double operator integral bounded from $\mathbf S_1$ to $\mathbf S_{1,\infty}$? (the Nazarov–Peller conjecture)
- Statement: For Lipschitz $f$ on $\mathbb R$ and Borel spectral measures $E_1,E_2$, is $\|\iint\frac{f(x)-f(y)}{x-y}dE_1(x)\,T\,dE_2(y)\|_{\mathbf S_{1,\infty}}\le C\|f\|_{\rm Lip}\|T\|_{\mathbf S_1}$? In particular, does $A-B\in\mathbf S_1$ imply $f(A)-f(B)\in\mathbf S_{1,\infty}$?
- Status: SOLVED (positive)
- Evidence:
  - M. Caspers, D. Potapov, F. Sukochev, D. Zanin, "Weak type commutator and Lipschitz estimates: resolution of the Nazarov–Peller conjecture", Amer. J. Math. 141 (2019) 593–610, DOI 10.1353/ajm.2019.0019, arXiv:1506.00778.
    - They prove $\|f(A)-f(B)\|_{1,\infty}\le c\|f'\|_\infty\|A-B\|_1$.
    - Thm 1.2: $\|T^{A,A}_{f^{[1]}}(V)\|_{1,\infty}\le c\|f'\|_\infty\|V\|_1$.
    - The two-measure version follows by the standard $2\times2$ block trick: take $A=\mathrm{diag}(A_1,A_2)$ and $V=\begin{pmatrix}0&T\\0&0\end{pmatrix}$.
  - Extension to commuting tuples: Caspers–Sukochev–Zanin, Ann. Inst. Fourier 68 (2018), DOI 10.5802/aif.3195.
  - Nazarov–Peller 2009 had only the rank-one case.
- Most recent confirmation of openness: not applicable.
- Best known results now: weak-type $(1,1)$ with an absolute constant, as above. The $\mathbf S_p$ consequence for $1<p<\infty$ was already known (Potapov–Sukochev, Acta Math. 2011).
- Searches done (2026-12-06):
  - OpenAlex citing works: P060 (19), P088 (20).
  - OpenAlex fulltext "Nazarov-Peller conjecture": 31.
  - arXiv `all:"Nazarov-Peller"`: 1 (CPSZ).
  - zbMATH "weak type Lipschitz estimate operator": 54 (untargeted).
  - MathOverflow "operator Lipschitz weak type": 3 (irrelevant).
  - WebSearch "Nazarov-Peller conjecture weak type S_{1,infinity} Lipschitz function f(A)-f(B) trace class resolved": 5 links (CPSZ; Caspers–Sukochev–Zanin).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P096-Q1: A probabilistic proof of the conditional-gauge upper bound (reverse Jensen)
- Statement: Give a probabilistic proof of the Frazier–Nazarov–Verbitsky bound $\mathbb E_{x,y}[e^{\int_0^\zeta q(X_t)dt}]\le\exp(C\,\mathbb E_{x,y}[\int_0^\zeta q(X_t)dt])$. Here $X$ is Brownian motion (or an $\alpha$-stable process) conditioned to hit $y$ before leaving $\Omega$; $\Omega$ has a quasi-metrically modifiable Green kernel; $q\ge0$; and $\|T\|_{L^2(q)\to L^2(q)}<1$.
- Status: STILL OPEN (a methodological question)
- Evidence:
  - No probabilistic proof was found in the 24 citing works, by fulltext search, or on the web.
  - The conditional-gauge literature proves finiteness/boundedness of the gauge, not this exponential-of-the-mean bound:
    - Chen, TAMS 2002, "Gaugeability and conditional gaugeability";
    - Chen–Song, "General gauge and conditional gauge theorems", Ann. Probab. 2002;
    - Chung–Zhao.
  - Later Verbitsky papers, whose sources I grepped, use only the analytic proof: Grigor'yan–Verbitsky arXiv:1511.03188; Frazier–Verbitsky arXiv:1509.09005 (Ann. Inst. Fourier 2017); Frazier–Verbitsky arXiv:2011.04083 (Schrödinger operators in uniform domains). The last says "the so-called Conditional Gauge Theorem fails in this setup".
- Most recent confirmation of openness: only Frazier–Nazarov–Verbitsky (J. London Math. Soc. 2014, DOI 10.1112/jlms/jdu057): "seems to be new. It would be interesting to see if it has a probabilistic proof." No later restatement was found.
- Best known results now: the analytic proof (FNV 2014, via Neumann-series kernel estimates and the quasi-metric property). Jensen gives the lower bound with $c=1$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P096: 24, titles scanned.
  - OpenAlex fulltext "conditional gauge": 410 (mostly gauge-theory noise).
  - arXiv `all:"conditional gauge"`: 17.
  - arXiv `all:"gauge" AND all:"reverse Jensen"`: ?.
  - zbMATH "conditional gauge Schrodinger Green function estimates": 1.
  - MathOverflow "conditional gauge": 5 (irrelevant).
  - WebSearch "probabilistic proof conditional gauge upper estimate Frazier Nazarov Verbitsky reverse Jensen conditioned Brownian motion": 5 links, none.
- Attack assessment: precision=vague ("a probabilistic proof" is not a well-defined target); tractability in a 2-day intense effort=low–medium; key difficulty=$\mathbb E_{x,y}\int q$ may be unbounded in $(x,y)$, so Khasminskii-type arguments, which need $\sup\mathbb E\int q<1$, do not apply directly; suggested angle=Khasminskii's lemma applied to $h$-transformed path segments, with a path decomposition at the last visits to dyadic Whitney regions, mirroring the quasi-metric iteration.

### P102-Q1: Haagerup-tensor triple operator integrals, $\mathbf S_p\times\mathbf S_q\to\mathbf S_r$ when $\frac1p+\frac1q>\frac12$
- Statement: Let $\Psi\in L^\infty\otimes_{\rm h}L^\infty\otimes_{\rm h}L^\infty$, $T\in\mathbf S_p$, $R\in\mathbf S_q$, with $\frac12<\frac1p+\frac1q\le1$. Must $\iiint\Psi\,dE_1\,T\,dE_2\,R\,dE_3\in\mathbf S_r$, with $\frac1r=\frac1p+\frac1q$?
- Status: SOLVED
- Evidence: A. B. Aleksandrov, V. V. Peller, "Multiple operator integrals, Haagerup and Haagerup-like tensor products, and operator ideals", Bull. LMS 49 (2017), DOI 10.1112/blms.12034, arXiv:1603.04910, zbMATH 1441.47022.
  - Thm 3.1, with $m=3$: if $p,q\in[2,\infty]$, the integral lies in $\mathbf S_r$, $\frac1r=\frac1p+\frac1q$, with norm $\le\|\Psi\|_{\rm h}\|T\|_{\mathbf S_p}\|R\|_{\mathbf S_q}$. They credit an anonymous referee for the extension to $p,q\ge2$.
  - Thm 4.1: the optimal ideal is $\mathbf S_r$ with $\frac1r=\frac1{p^\sharp}+\frac1{q^\sharp}$, where $p^\sharp=\max\{p,2\}$. Hence the property fails whenever $\min\{p,q\}<2$.
  - So the answer is yes for $p,q\ge2$ (e.g. $p=q=3$) and no if $\min\{p,q\}<2$. The positive results in the same paper that allow $p<2$ concern Haagerup-like tensor products ($L^\infty\otimes_{\rm h}L^\infty\otimes^{\rm h}L^\infty$), a different class.
- Most recent confirmation of openness: not applicable.
- Best known results now: complete answer as above.
- Searches done (2026-12-06):
  - OpenAlex citing works of P102: 27, titles scanned.
  - arXiv `all:"Haagerup tensor product" AND all:"operator integrals"`: 2.
  - OpenAlex fulltext "triple operator integrals Haagerup tensor product": 0.
  - zbMATH "triple operator integrals Haagerup tensor product": 3.
  - WebSearch "Haagerup tensor product triple operator integrals S_p S_q into S_r 1/r=1/p+1/q Aleksandrov Peller": 5 links.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P102-Q2: Hilbert–Schmidt Lipschitz estimate for Lipschitz functions of noncommuting pairs
- Statement: For Hermitian $N\times N$ pairs, with $f(A,B)=\sum f(a_i,b_k)P_iQ_k$, is there an absolute $C$ (independent of $N$) such that $\|f(A_1,B_1)-f(A_2,B_2)\|_{\mathbf S_2}\le C\|f\|_{\rm Lip}\max\{\|A_1-A_2\|_{\mathbf S_2},\|B_1-B_2\|_{\mathbf S_2}\}$ for all Lipschitz $f$ on $\mathbb R^2$?
- Status: SOLVED (negative)
- Evidence:
  - The published version of the paper itself, Aleksandrov–Nazarov–Peller, Adv. Math. 295 (2016) 1–52, DOI 10.1016/j.aim.2016.02.030, contains a construction, due to an anonymous referee, showing that no such estimate holds. arXiv:1505.07173 has only v1, which still poses the Problem (7.5).
  - Source: Aleksandrov–Peller, "Functions of perturbed pairs of noncommuting contractions", Izv. Math. 84 (2020), no. 4, DOI 10.1070/IM8876, arXiv:1808.08566:
    - "it was observed by the anonymous referee of [ANP] that unlike in the case of commuting self-adjoint operators, there is no Lipschitz type estimates for $\|f(A_1,B_1)-f(A_2,B_2)\|_{\mathbf S_2}$ for Lipschitz functions $f$ on $\mathbb R^2$, see [ANP]";
    - "The construction is given in [ANP]. We conjecture that the same result must hold in the case of functions of noncommuting contractions."
  - I could not view the published construction itself (the publisher page timed out).
  - Peller's survey (arXiv:2402.09853) and Aleksandrov–Peller arXiv:2608.16731 (2026) discuss only $B^1_{\infty,1}$ estimates.
- Most recent confirmation of openness: not applicable. Residuals:
  - (settled 2026-12-22) the growth in $N$ of the best constant: it has the exact order $\sqrt N$, by an elementary example and a trivial upper bound (remark of this project with complete proof, `catalog/recheck/sheetcheck_f.md`, Section 4; the example is also an independent proof of the negative answer);
  - the Aleksandrov–Peller conjecture for noncommuting contractions (2019).
- Best known results now:
  - Lipschitz-type estimates hold in $\mathbf S_p$, $1\le p\le2$, for $f\in B^1_{\infty,1}(\mathbb R^2)$, and fail for $p>2$ and in operator norm (ANP).
  - For commuting pairs, (7.5) holds (Birman–Solomyak; Kissin–Potapov–Shulman–Sukochev for $1<p<\infty$).
  - For merely Lipschitz $f$ in $\mathbf S_2$, the estimate fails for noncommuting pairs (ANP published version).
- Searches done (2026-12-06):
  - OpenAlex citing works of P102: 27, titles scanned.
  - arXiv `all:"noncommuting self-adjoint operators"`: 11.
  - OpenAlex fulltext "functions of noncommuting self-adjoint operators": 24.
  - zbMATH "functions of noncommuting self-adjoint operators perturbation": 9.
  - MathOverflow "functions of noncommuting self-adjoint operators": 0.
  - WebSearch "Lipschitz functions of noncommuting self-adjoint operators Hilbert-Schmidt norm no Lipschitz type estimate Aleksandrov Nazarov Peller": 5 links. They show only the arXiv v1 problem statement, so the answer is visible only in the published version and in the 2019 paper.
  - Source greps of arXiv:1808.08566, 2402.09853, 2608.16731.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=not applicable (solved; the $N$-dependence is settled as well, see the residuals above); key difficulty=none; suggested angle=none.

### P124-Q1: A uniform upper bound for the extremal solution of the Gelfand problem with strong advection, for general nonlinearities
- Statement: In the GMN setting (unit disc, advection of strength $\alpha$, convex nondecreasing $C^1$ Osgood-type $f$, admissible $\varphi,\psi$), does $u^*_\alpha(0)\le cA$ hold with $f'(A)=C\log\alpha$, for all such $f$, without the growth-regularity hypothesis of GMN Theorem 1.3?
- Status: SOLVED (preprint), since 2026-12-20. Earlier UNCLEAR (claimed solved by an unrefereed preprint, arXiv:2607.22306, whose upper-bound proof the checker read). Re-check of 2026-12-20 (`catalog/recheck/second_check_N177.md`): both proofs (Thm 1.1 upper bound, Thm 1.2 lower bound) checked line by line, no gap; the preprint is an undergraduate research project carried out under the guidance of Gordon and Nazarov (two of the three authors of the source), human-written, undisputed, v1 only, unrefereed. Counted under the policy's first bullet (see `catalog/INSTRUCTIONS_openness.md`, clarification of 2026-12-20).
- Evidence: A. Czemerinski, A. Mikheyenko, N. Tannas, P. Yao, "Gelfand-type problem for turbulent jets: sharp $L^\infty$ bound on extremal solutions", arXiv:2607.22306 (July 2026; an REU project that thanks Gordon and Nazarov).
  - Thm 1.1: for any fixed admissible $\varphi,\psi,f$ there are $\alpha_0,c,C$ with $u^*_\alpha(0)\le cA$, $f'(A)=C\log\alpha$, for all $\alpha\ge\alpha_0$. These are exactly GMN's hypotheses, without the extra hypothesis.
  - Thm 1.2: a matching lower bound $u^*_\alpha(0)\ge\tilde c\tilde A$, $f'(\tilde A)=\tilde C\log\alpha$.
  - Second independent complete reading of both proofs (2026-12-22, `catalog/recheck/deep_check_N177_B.md`): no gap; repairs of one line each.
  - I checked the proof of Lemmas 3.1–3.4: semi-stability with a logarithmic cutoff in the inner region $r\le\alpha^{-1/2}$, plus convexity. Concretely it gives $u^*_\alpha(0)\le2A$ with $f'(A)=\frac{8}{IK}\log\alpha$.
- Most recent confirmation of openness: not applicable.
- Best known results now: $u^*_\alpha(0)\asymp$ the solution of $f'(A)\asymp\log\alpha$, i.e. $\tilde c\tilde A\le u^*_\alpha(0)\le cA$, for every admissible $f$ (arXiv:2607.22306). For $f=e^u$ this gives $u^*_\alpha(0)\asymp\log\log\alpha$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P124: 12, titles scanned (arXiv:2607.22306 among them).
  - arXiv `all:Gelfand AND all:"turbulent jets"`: 2.
  - OpenAlex fulltext "Gelfand-type problem for turbulent jets": 10.
  - zbMATH "Gelfand-type problem turbulent jets": 2.
  - WebSearch "Gelfand-type problem turbulent jets extremal solution L infinity bound general convex nonlinearity sharp": 5 links (the preprint).
- Attack assessment: precision=vague as originally posed ("reasonable bound"), precise as resolved; tractability in a 2-day intense effort=not applicable (solved); key difficulty=none; suggested angle=none.

### P126-Q1: Sharpness of the chemotactic half-time bound $\tau_C\lesssim L^2/\gamma+\log\gamma$
- Statement: In the radial setting of KNRY Theorem 1.1, with $\rho_1(\cdot,0)$ located at distance $\sim L$ and $M_0\epsilon/\gamma,\gamma,M_0/\theta\ge B$, prove the matching lower bound $\tau_C\gtrsim L^2/\gamma$, possibly up to a $\log\gamma$ factor. More generally, is $\tau_C\approx L^2/\max\{\gamma,\log(\epsilon M_0)\}$?
- Status: STILL OPEN
- Evidence:
  - No lower bound for $\tau_C$ was found.
  - Follow-ups give only upper bounds or treat other models:
    - Gong–Kiselev, "Chemotactic reaction enhancement in one dimension", Comm. Math. Sci. 22 (2024), arXiv:2103.14623 (1D);
    - De Andrade–Kiselev, "Chemotaxis and reactions in anomalous diffusion dynamics", arXiv:2412.19940 (SIAM J. Math. Anal. 2026; single density, fractional diffusion);
    - An–Kiselev–Yao, "Reaction enhancement by flux-limited chemotaxis", arXiv:2508.13704, J. Math. Biol. 92 (2026), DOI 10.1007/s00285-026-02383-5 (flux-limited model, upper bounds).
- Most recent confirmation of openness: the published version (JEMS 25 (2023) 2641–2696, DOI 10.4171/JEMS/1247) keeps "We believe that, possibly up to a logarithmic in $\gamma$ correction, the result of Theorem 1.1 is sharp". No later statement was found.
- Best known results now:
  - Upper bounds: $\tau_C\lesssim L^2/\gamma+\log\gamma$ (Thm 1.1); a quarter of the mass reacts by time $C_1L^2/\gamma$ (Thm 7.3).
  - Lower bounds exist only without chemotaxis: $\tau_D\gtrsim L^2/\log(\epsilon M_0)$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P126: 17, titles scanned.
  - OpenAlex fulltext "chemotaxis and reactions in biology": 17.
  - arXiv `all:chemotaxis AND all:reaction AND all:"half-time"`: 0.
  - arXiv `all:"Fokker-Planck" AND all:"logarithmic potential" AND all:chemotaxis`: ?.
  - zbMATH "chemotaxis reactions biology Kiselev Nazarov": 1.
  - WebSearch "chemotaxis reaction enhancement half-time lower bound sharp Kiselev Nazarov Ryzhik Yao L^2/gamma": 5 links (KNRY and a talk; no lower bound).
- Attack assessment: precision=semi (the class of data and the meaning of "sharp" are not fixed); tractability in a 2-day intense effort=medium; key difficulty=$\rho_2$ (hence the drift) evolves, so one needs comparison with the strongest admissible radial drift; suggested angle=use the paper's radial mass-comparison principle (Prop. 4.2) against the point-mass drift $-(\gamma/2)\log r$, under which $|X|^2$ is a time-changed squared Bessel process of negative dimension with explicit hitting times; a large-deviation bound should give $\tau_C\gtrsim L^2/(\gamma+\log(\epsilon M_0))$.

### P126-Q2: $\gamma$-free $L^1\to L^\infty$ bound for the Fokker–Planck flow with the flat-top logarithmic potential
- Statement:
  - (a) For the flat-top potential $H$ of KNRY (4.11), $H=-(\gamma/4)\log r$ for $r\ge1$, do solutions of $\rho_t-\Delta\rho+\nabla\cdot(\rho\nabla H)=0$ satisfy $\|\rho(t)\|_\infty\le C\|\rho_0\|_1$ for $t\ge1$ with $C$ independent of $\gamma$?
  - (b) Can the $\log\gamma$ delay in KNRY Theorem 6.2, and hence in $\tau_C$, be removed?
- Status: STILL OPEN
- Evidence: Nothing found beyond the paper. KNRY Theorem 3.1 gives $\|\rho(t)\|_\infty\le C\gamma\|\rho_0\|_1$, and the published JEMS version keeps Remark 6.3 unchanged: "We can not show this and settle here for the $\log\gamma$ correction".
- Most recent confirmation of openness: KNRY, JEMS 25 (2023), Remark 6.3 (quoted above). No later work found.
- Best known results now:
  - $\beta\le1$ in $\sup_{t\ge1}\|\rho(t)\|_\infty\le C\gamma^{\beta}\|\rho_0\|_1$.
  - A $\log\gamma$-free transport estimate without equilibration information (KNRY §7).
  - The cataloguer's heuristic and numerics suggest that (a) is false, with $\beta=\frac14$ for radial data and $\beta=\frac12$ (up to logs) for general data.
- Searches done (2026-12-06):
  - OpenAlex citing works of P126: 17.
  - OpenAlex fulltext "chemotaxis and reactions in biology": 17.
  - zbMATH: 1, as above.
  - WebSearch "Fokker-Planck logarithmic potential flat top L^1 to L^infinity bound independent of gamma chemotaxis Remark 6.3": 5 links (weak-confinement papers; irrelevant).
- Attack assessment: precision=precise for (a), semi for (b); tractability in a 2-day intense effort=medium–high for disproving (a); key difficulty=making the arrival-window argument rigorous; suggested angle=follow the cataloguer's 4-step sketch:
  1. By the inverse-gamma law of the hitting time of the negative-dimension squared Bessel process, at least $\frac14$ of a ring of mass started at $L\approx\sqrt{\gamma/2}$ crosses $r=1$ within a time window of length $O(\gamma^{-1/2})$.
  2. That mass is then pushed into $|r-1/\sqrt2|\lesssim\gamma^{-1/2}\sqrt{\log\gamma}$.
  3. It diffuses only about $\gamma^{-1/4}$ into the plateau by the end of the window.
  4. Hence $\|\rho\|_\infty\gtrsim\gamma^{1/4}$ at some $t\ge1$; then find the optimal exponent $\beta$.
- 2026-12-31, 06:18 PT: literature status unchanged (the titles of the 18 works that cite the source were read; none is on this question). **Both parts are settled by this project** (sheet N179). (a) is false: the exact order of the loss is $\gamma^{1/2}\log\gamma$ for $t\in[1,2]$, and $\gamma^{1/4}$ for radial data (December 2026, `targets/chemotaxis-bound/AUDIT.md`). (b) is true: KNRY Theorem 6.2 holds with $t_1=C(1+\log\sigma^{-1})$, for all bounded data and all large $\gamma$, with absolute constants, and Theorems 6.4 and 6.7 with it (31 December 2026; hostile audit and blind reconstruction, `targets/chemotaxis-delay/AUDIT.md`; complete proof in the appendix of the sheet). In the half-time bound the $+\log\gamma$ is not needed, either (sheet N178; known in substance from KNRY Theorem 7.3).

### P134-Q1: Bounded decaying solutions of $(Ax)'=-x+\mathcal G(x)$ that are not small in $H^1$
- Statement: For the degenerate equation $(d/dt)(Ax)=-x+\mathcal G(x)$, with $A$ bounded self-adjoint (possibly one-to-one but not boundedly invertible), construct weak solutions $x\in L^\infty(0,\infty)$ that decay as $t\to\infty$ but do not lie in the small-$H^1(0,\infty)$ stable manifold of Pogan–Zumbrun. The motivating case is the bilinear Boltzmann nonlinearity $\mathcal G(x)=B(x,x)$, small only locally. Equivalently, extend trajectories of that manifold backward in time while keeping them bounded.
- Status: STILL OPEN
- Evidence: There are no citing works (OpenAlex: 0) and no later paper by Zumbrun, Pogan or Nazarov on this.
- Most recent confirmation of openness: only Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022), DOI 10.3934/krm.2022012, §5: "An interesting remaining open problem is to construct $L^\infty$ decaying solutions ... that are not small in $H^1$".
- Best known results now:
  - Every solution that is eventually small in $L^\infty$ is $C^\infty$, decays exponentially, and eventually lies on the $H^1$ stable manifold (NZ Thm 1.3).
  - For $\mathcal G=0$ such solutions are explicit: $e^{-tA^{-1}}h$ with $h\in\Sigma_s\setminus\mathrm{Range}|A|^{1/2}$.
- Searches done (2026-12-06):
  - OpenAlex citing works of P134: 0.
  - arXiv `all:"degenerate evolution equation" AND all:Boltzmann`: 5.
  - arXiv `all:"kinetic shock"`: 12.
  - Further arXiv searches on Boltzmann shocks (3) and large-amplitude shocks (0).
  - OpenAlex fulltext "degenerate evolution equation with application to Boltzmann": 1.
  - zbMATH "degenerate evolution equation Boltzmann shock": 8.
  - MathOverflow "Boltzmann shock profile existence": 0.
  - WebSearch "Nazarov Zumbrun degenerate evolution equation (Ax)'=-x+G(x) backward uniqueness counterexample Boltzmann shock": 5 links, none.
- Attack assessment: precision=semi (the class of $\mathcal G$ and the meaning of "not small in $H^1$" are not fixed); tractability in a 2-day intense effort=medium for globally Lipschitz $\mathcal G$ (constant $\le\frac14$), low for the bilinear case; key difficulty=$L^\infty$ control, since the multiplier $(i\omega A+I)^{-1}$ is bounded on $L^2$ but not on $L^\infty$; suggested angle=in the Lipschitz case, perturb $e^{-tA^{-1}}h$, $h\notin\mathrm{Range}|A|^{1/2}$, by an $L^2$ contraction, then use NZ Remark 1.5 for smoothing and pointwise bounds.
- Addition of 2026-12-21: answered by this project (sheet N180, `targets/bounded-not-h1/AUDIT.md`; hostile audit and blind reconstruction passed), for the bilinear model in the range of solutions that are small in $L^\infty$: under (1.2) every bounded weak solution is in $H^1(0,\infty)$ if and only if the positive part of $A$ has closed range, and otherwise there are arbitrarily small, exponentially decaying solutions with $\int_0^1|x'|^2dt=\infty$. The status in the literature stays STILL OPEN (no citing works found on 2026-12-21; no later paper by the authors). Literature missing above: A. Pogan, K. Zumbrun, J. Math. Anal. Appl. 475 (2019), 190–202, arXiv:1701.04443, Theorem 1.5 (a full stable manifold for special bilinear maps, which yields such solutions for these maps); for $A\ge0$ the classical stability theorem for fully nonlinear parabolic equations (Da Prato–Lunardi, Arch. Rational Mech. Anal. 101 (1988), 115–141).

### P134-Q2: Backward uniqueness for $(Ax)'=-x+\mathcal G(x)$ under the smoothness condition (1.2)
- Statement: Assume $\mathcal G\in C^\infty$, $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\frac14$, and all derivatives bounded. If $x_1,x_2\in L^\infty(0,\infty)$ are weak solutions with $x_1=x_2$ on $[t',\infty)$, must $x_1=x_2$ on $(0,\infty)$?
- Status: STILL OPEN
- Evidence: Nothing found (0 citing works; searches as in P134-Q1).
- Most recent confirmation of openness: only NZ 2022, §5 ("A related very interesting open problem ... is the question of backward uniqueness").
- Best known results now:
  - Forward uniqueness of small $L^\infty$ solutions (NZ).
  - Linear case: forward and backward uniqueness for Cauchy data in $\Sigma_s$ or $\Sigma_u$ (NZ Remark 3.6).
  - Both solutions are $C^\infty$ on $(0,\infty)$ with $|x^{(k)}(t)|\le Ct^{-k}$ (NZ Thm 1.3).
- Searches done (2026-12-06): as in P134-Q1.
- Attack assessment: precision=precise; tractability in a 2-day intense effort=low–medium; key difficulty=the difference solves $Ae'=-e+M(t)e$ with $\|M(t)\|\le\frac14$, a perturbation of the same order as the principal part, so Agmon–Nirenberg log-convexity does not apply directly; suggested angle=two observations:
  - For positive $A$ and constant $M$, $K=A^{-1/2}(I-M)A^{-1/2}$ has numerical range in the sector $|\arg z|\le\arctan\frac13$, so $-K$ generates an analytic, injective semigroup, which gives backward uniqueness.
  - For $C^\infty$ $\mathcal G$, the derivative $M'(t)$ is bounded on compact subsets of $(0,\infty)$, whereas the cascade mechanism of P134-Q3 needs $\|M'\|\sim L^2/\alpha_n\to\infty$. This suggests the answer is "yes".
  - So try log-convexity for sectorial forms with bounded $M'$.
- Addition of 2026-12-21: answered by this project, **in the negative** (sheet N181, `targets/smooth-backward-nonuniqueness/AUDIT.md`; hostile audit and blind reconstruction passed): for every $\gamma\in(0,\frac14]$ and every $s>1$ there are a compact, injective, positive self-adjoint $A$ and $\mathcal G$ with (1.2), $\sup\|D\mathcal G\|\le\gamma$, of Gevrey order $s$, and two bounded $C^\infty$ solutions that coincide for $t\ge t_*$ and differ at every $t<t_*$. So the expectation "yes" in the assessment above was wrong: a bounded $M'(t)$ does not help if $M(t)$ is not self-adjoint. The status in the literature stays STILL OPEN (no citing works found on 2026-12-21). Literature missing above: J.-L. Lions, B. Malgrange, Math. Scand. 8 (1960), 277–286, Problem 3.4 (the linear version, for coercive non-symmetric forms smooth in $t$; also answered in the negative by the same examples; recalled in J. Johnsen, arXiv:1912.09372, Remark 11, and close to Problem 27 of arXiv:2410.00416); A. Pliś, J. Math. Mech. 9 (1960), 557–562, and Comm. Pure Appl. Math. 14 (1961), 599–617 (the mechanism, for elliptic equations). Positive results of this project, on the same sheet: analytic and quasi-analytic $\mathcal G$. Open: the bilinear model with solutions that are not small.

### P134-Q3: Can backward uniqueness fail for Lipschitz $\mathcal G$ with small Lipschitz constant?
- Statement: Find, or rule out, the following: a bounded self-adjoint $A$; a Lipschitz $\mathcal G:\mathbb H\to\mathbb H$ with $\mathcal G(0)=0$ and small $\mathrm{Lip}(\mathcal G)$; and two small $L^\infty(0,\infty)$ weak solutions of $(Ax)'=-x+\mathcal G(x)$ that coincide for $t\ge t'$ but not on $(0,t')$.
- Status: STILL OPEN (in the literature)
- Evidence: Nothing found (0 citing works; searches as in P134-Q1; the WebSearch above found no counterexample).
- Most recent confirmation of openness: only NZ 2022, §5 ("an interesting preliminary question is whether backward uniqueness of small $L^\infty(0,+\infty)$ solutions can fail for the same class of Lipschitz $\mathcal G$ with small Lipschitz norm").
- Best known results now: forward uniqueness in this class (NZ). Finite-dimensional counterexamples are impossible.
- Searches done (2026-12-06): as in P134-Q1, plus the WebSearch on backward-uniqueness counterexamples for degenerate equations (only generic results).
- Attack assessment: precision=precise; tractability in a 2-day intense effort=high; key difficulty=building one curve $x(t)\to0$ in finite time whose map $x\mapsto g:=(Ax)'+x$ is $O(L)$-Lipschitz, after which Kirszbraun extends it to $\mathcal G$; suggested angle=the explicit cascade below (my unverified sketch, which seems to close):
  - Take $A=\mathrm{diag}(\alpha_n)$ with $\alpha_{n+1}=(1-cL)\alpha_n$.
  - On window $n$, set $x=r(\cos\theta\,e_n+\sin\theta\,e_{n+1})$, ramping $\theta$ from $0$ to $\pi/2$ with $\theta'\le L/\alpha_n$, and $r'=-\lambda r$ with $\lambda$ moving smoothly from $1/\alpha_n$ to $1/\alpha_{n+1}$.
  - Then $|g|\lesssim(1+c)Lr$ and $|g'|\lesssim L|x'|$, and $|x'|=(1+O(L^2))|r'|$ with $r$ strictly decreasing. Hence $|g(t)-g(s)|\lesssim L|x(t)-x(s)|$ on the curve together with $0$.
  - The windows have length $\sim\alpha_n/L$, so $x$ reaches $0$ at $t'\approx\frac{\pi}{2L}\sum_n\alpha_n<\infty$. Kirszbraun then gives $\mathcal G$, and $x_2\equiv0$ is the second solution.

### P134-Q4: Existence of large-amplitude Boltzmann shock profiles (the "structure problem")
- Statement: For the steady Boltzmann equation (hard spheres), prove that planar shock profiles connecting Maxwellian end states exist at arbitrary (large) amplitude, i.e. at every Mach number $M>1$.
- Status: STILL OPEN
- Evidence: Only small-amplitude existence is known:
  - Caflisch–Nicolaenko; Liu–Yu; Métivier–Zumbrun; Pogan–Zumbrun (center manifolds, arXiv:1612.05676);
  - Wynter, non-cutoff hard potentials, arXiv:2411.00971;
  - Duan–Li–Zhang, binary gas mixtures, arXiv:2608.23056 (Aug 2026);
  - weak Landau shocks, arXiv:2402.01581.
  - Hydrodynamic-limit results toward Riemann solutions with shocks (arXiv:2605.24392, 2026) also need small wave strength.
- Most recent confirmation of openness: an online open-problem database entry (OP-00577, "Hard-sphere Boltzmann shock profiles at arbitrary Mach number", 2026) lists it as open. NZ 2022, §5: "Existence of large Boltzmann shocks- the 'structure problem' of Ruggeri et al- is a major open problem".
- Best known results now: small-amplitude profiles for hard spheres and several extensions, as listed. The tails of profiles are smooth and lie on the $H^1$ stable manifold if they are small in $L^2(M_\pm^{-1}dv)$ (NZ §4; restriction added on 2026-12-22, see the last line of this block).
- Searches done (2026-12-06):
  - As in P134-Q1.
  - OpenAlex fulltext "large-amplitude Boltzmann shocks": 4.
  - WebSearch "existence of large-amplitude Boltzmann shock profiles structure problem open 2026": 5 links; open, with only small-amplitude results.
- Attack assessment: precision=semi; tractability in a 2-day intense effort=low; key difficulty=global analysis far from the fluid regime (no small parameter); suggested angle=none for a 2-day effort.
- *22 December 2026.* Still open for the Boltzmann equation. For the BGK model of the Boltzmann equation shock profiles exist at every Mach number, and for finite velocity models at every amplitude under explicit conditions (verified: hostile audit and blind reconstruction, `targets/boltzmann-shock-profiles/AUDIT.md`; new as far as we can tell). Weak shocks for the BGK model of gas dynamics were known (Cuesta–Hittmeir–Schmeiser 2009, Section 4); their review says that for systems only small amplitudes are available. New searches (arXiv, zbMATH, OpenAlex, web): no existence result for the Boltzmann equation at large Mach number.
- Addition of 2026-12-22 (07:45 PT): answered by this project (sheet N183, `targets/boltzmann-shock-profiles/AUDIT.md`; hostile audit and blind reconstruction passed): shock profiles exist at every Mach number $M>1$, for hard spheres (smooth in $(x,v)$, Gaussian tails, exponential convergence with all derivatives) and for the kernels $|v-v_*|^\gamma b(\cos\theta)$, $0\le\gamma\le1$, $b\ge0$ bounded (weaker convergence). Open: uniqueness, monotonicity, stability; unbounded $b$, no cut-off, soft potentials. No published solution was found (searches of 22 December 2026). The statement on the tails (NZ §4) is for tails that are small in $L^2(M_\pm^{-1}dv)$; for hard spheres and Mach numbers above $1.939$ the upstream tail is not in this space.
- 2026-12-29 (14:54 PT): status unchanged (answered by this project; recorded on 2026-12-22, 08:12 PT). Two later independent proofs for hard spheres, unrefereed, statements read, not checked by us: K. Jin, *Hard-sphere Boltzmann shock profiles at arbitrary Mach number*, Hexagon 2612.07595v1 (25 December 2026; first public on 24 December, 21:53 UTC), Theorem 1; D. Wynter, *Large-amplitude shock profiles for the hard-sphere Boltzmann equation*, formal proof, DOI 10.5281/zenodo.25736362 (29 December 2026; repository public since 01:31 UTC of this day), with uniqueness up to translation for weak shocks in a weighted class and analyticity in $x$. Wynter states that private versions existed on 15 and 21 December and calls the three results independent.
