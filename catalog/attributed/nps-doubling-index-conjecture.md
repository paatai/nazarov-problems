# Average doubling index of Laplace eigenfunctions on surfaces (Nazarov–Polterovich–Sodin conjecture)

**Status: OPEN, both the strong and the weak form, for \(C^\infty\) metrics. (The weak form holds for real-analytic metrics, Donnelly–Fefferman.)**

## Origin
Associated with F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005). Logunov–Malinnikova state it as a conjecture of these three authors; I did not locate the statement in the 2005 paper itself.

## Citing works
- A. Logunov, E. Malinnikova, *Review of Yau's conjecture on zero sets of Laplace eigenfunctions*, Current Developments in Mathematics 2018. arXiv:1908.01639. §3.5.
- The same statement appears in Logunov's slides (Chalmers seminar 2020; 8ECM 2021, "Nodal geometry").

## Attributing text (verbatim)
Logunov–Malinnikova, §3.5 "Yau's conjecture and distribution of doubling indices":
> "Let \(M\) be covered by \(\sim\lambda\) geodesic discs \(B_i\) of radius \(C/\sqrt\lambda\) so that each point of \(M\) is covered at most \(C_1\) times and \(\varphi_\lambda\) is zero at the center of each disc \(B_i\).
> **Conjecture (Nazarov, Polterovich and Sodin).** There is a numerical constant \(C\) (independent of \(\lambda\) and of the covering) such that \(\frac{\sum N(B_i)}{\#B_i}\le C\).
> In view of (4) the latter conjecture is equivalent to the Yau conjecture in dimension 2.
> **Weak form of the conjecture.** At least half of \(B_i\) have a bounded doubling index.
> **Comment.** The weak conjecture implies the quasi-symmetry conjecture: \(c<\frac{H^2(\varphi_\lambda>0)}{H^2(\varphi_\lambda<0)}<C\)."

8ECM 2021 slides (Logunov) add:
> "In the case when the metric is real analytic Donnelly and Fefferman proved the weak conjecture on the distribution of doubling indices and used it show that quasisymmetry holds."

## Restatement
Let \((M,g)\) be a closed smooth surface and \(\Delta\varphi_\lambda+\lambda\varphi_\lambda=0\). Let \(N(B)=\log_2\frac{\sup_{2B}|\varphi_\lambda|}{\sup_B|\varphi_\lambda|}\) be the doubling index.

- **Strong NPS:** the average of \(N(B_i)\) over a bounded-overlap cover by \(\lambda^{-1/2}\)-discs centred on the nodal set is \(O(1)\). This is equivalent to \(\mathcal H^1(Z_{\varphi_\lambda})\le C\sqrt\lambda\), the upper bound in Yau's conjecture in dimension 2.
- **Weak NPS:** a fixed proportion of the discs have \(N(B_i)=O(1)\). This implies quasi-symmetry of the positive and negative sets.

## Known
- **Upper bound:** \(\mathcal H^1(Z)\le C\lambda^{3/4-\varepsilon}\) (Logunov–Malinnikova).
- **Sign asymmetry:** NPS proved a local bound of order \(\log\lambda\log\log\lambda\).
- **Real-analytic metrics:** Donnelly–Fefferman.

A web summary claimed that Logunov–Nazarov proved quasi-symmetry. The cited slides do **not** say this, so the claim is treated as unverified.

## Assessment
The strong form is famous-hard (Yau, 2D). The weak form / quasi-symmetry is hard, and Nazarov is reportedly working on it with Logunov (talks, unverified). Precise. Not a near-term target; recheck the 2024–2026 arXiv for Logunov–Nazarov.
