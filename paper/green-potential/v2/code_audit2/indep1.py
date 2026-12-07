from mpmath import mp, mpf, log, pi, sqrt, nsum, inf
mp.dps = 30
c0 = mpf(3)**-6
alpha = log(2)/log(3)
kappa = mpf(1)/100

def eps(N): return c0**2*mpf(9)**-N/16
def lam(N): return mpf(8)**-N
def ell(N): return c0/4*lam(N)*mpf(3)**-N
def uN(N): return eps(N)/16
def aN(N): return kappa*N**2*lam(N)
def bN(N): return kappa*mpf(2)**(-mpf(N)/2)
def Llen(N): return mpf(18)/16*lam(N)

# (i) int u^{-1} dm with the crude bound 1+t^2 >= 1
far = 1/kappa
B = 0
A = 0
D = 0
for N in range(1, 400):
    lenB = Llen(N) + 2*mpf(2)**(-N-2)
    lenA = Llen(N) + 2*lam(N)
    nd = 2**N - 1
    lenD = nd*2*ell(N)
    if N >= 2:
        B += (lenB - lenA)/bN(N)
    A += (lenA - lenD)/aN(N)
    D += lenD/uN(N)
tot = far + (A + B + D)/pi
print("int u^-1 dm <= ", far, B/pi, A/pi, D/pi, "total", tot)

# C_V = 2(16/c0^2)^(1-alpha): sup_x omega([x-e,x+e])/(2e) <= 2 e^(alpha-1)
CV = 2*(16/c0**2)**(1-alpha)
print("C_V", CV)
# local (A_N minus dips) term for (u,v): a_N ||V_N||_inf
for N in range(1, 8):
    print(N, "a_N*C_V*(9/4)^N =", aN(N)*CV*(mpf(9)/4)**N, " 2x:", 2*aN(N)*CV*(mpf(9)/4)**N)

# (w,u) near-field diagonal term a_M * 2 lambda_M s_z / ell_M (s_z<=1), with/without 1/pi^2
for M in range(1, 8):
    t = aN(M)*2*lam(M)/ell(M)
    print(M, "a_M*2lam/ell =", t, " /pi^2:", t/pi**2)
