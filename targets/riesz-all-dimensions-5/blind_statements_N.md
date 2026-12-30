Curated by Paata Ivanisvili

# Statement for a blind check (constructor E, Theorem N)

**Setting.** d>=2, 1<s<d real, s not an integer, K(z)=z|z|^{-s-1} on R^d. nu is a non-negative Borel measure on R^d, finite on bounded sets, with int int_{BxB}|x-y|^{1-s}dnu(x)dnu(y)<oo for all balls B. U_r(x)=int_{|x-y|<=r}|x-y|^{1-s}dnu(y).

**Theorem N.** There are z_0 in (0,1) and C_1, depending only on s and d, such that the following holds. Let Omega in R^d be open, phi>=0 a Lipschitz function with compact support in Omega, and G a Borel vector field on Omega such that
(n1) 1/2 int int_{|x-y|<=1}K(x-y).(X(x)-X(y))dnu(x)dnu(y)=-int G.X dnu for all Lipschitz fields X: R^d->R^d with compact support in Omega;
(n2) N_0:=int phi^2(1+U_1+|G|)dnu+int int_{|x-y|<=1}|phi(x)-phi(y)|^2|x-y|^{-s-1}dnu(x)dnu(y)<oo.
Then int phi^2U_rdnu<=C_1N_0r^{z_0} for all 0<r<=1.

*May be used:* for every bounded Borel field a: R^d->R^d with compact support
int int(a(x).(x-y))(a(y).(x-y))|x-y|^{-s-1}dnu dnu<=(s-1)^{-1}int int a(x).a(y)|x-y|^{1-s}dnu dnu.

**Task.** Decide whether the theorem is true, and prove or refute it independently.
