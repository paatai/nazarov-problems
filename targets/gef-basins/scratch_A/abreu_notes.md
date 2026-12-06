# Notes on Abreu 2022 (arXiv:2210.06721), e-print source checked 2026-12-06

The e-print source was downloaded and inspected; it was then deleted from this folder. Line numbers refer to the main TeX
file of the e-print.

* Model: $F(z)=\sum a_k z^k/\sqrt{k!}$ with standard complex Gaussian $a_k$. The proof uses the covariance
  $\mathbb E\,\nabla'F(z)\overline{\nabla'F(w)}=L_1^0(|z-w|^2)e^{z\bar w}=(1-|z-w|^2)e^{z\bar w}$, around line 928. The
  function studied is $H(z)=|F(z)|^2e^{-|z|^2}$, and $U=\log\sqrt H$ is the NSV potential.
* Normalisation (lines 383–407): the average number $\mathcal N^{\mathcal X}$ is defined by
  $\mathbb E\,\mathcal X(\Omega)=\int_\Omega\mathcal N^{\mathcal X}\,d\nu$, with $d\nu=\frac1\pi dz$ and $dz$ the Lebesgue
  measure. The zeros have $\mathcal N^{zer}=1$.
* Theorem 1 (lines 433–440): all local minima of $H$ are zeros of $F$. The remaining critical points are zeros of
  $\nabla'_zF$, with average number $\mathcal N^{crit}=5/3$, split into $\mathcal N^{\max}=1/3$ local maxima and
  $\mathcal N^{sadd}=4/3$ saddles.
* Lines 442–447 state $\mathbb E(\mathcal X_{\max}(\Omega))=\frac13|\Omega|$ with $|\Omega|$ the Lebesgue measure. This is
  inconsistent with the definition above by a factor $\pi$; the correct value is $|\Omega|/(3\pi)$.
* Proof (lines 783–1075): Kac–Rice via "[level, Theorem 6.2]" (Azaïs–Wschebor). The 3-dimensional Gaussian vector
  $(\nabla'F,\nabla'\nabla'F,\nabla''\nabla'F)$ is used, and the $1/\pi$ factor is absorbed into $\nu$. The integrals over
  $\{|u|^2>|v|^2\}$ and $\{|u|^2<|v|^2\}$ give $1/3$ and $4/3$. Hypothesis (iv) of Thm 6.2 (no degenerate zeros) is not
  verified, and the restriction of the Rice integral to a sign of the determinant is not justified. His matrix $D(F)$ has
  determinant $|F|^2\det\operatorname{Hess}(2U)$, which is minus the Jacobian of $\nabla'F$ at critical points.
