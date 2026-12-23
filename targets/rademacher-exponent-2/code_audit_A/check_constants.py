# Curated by Paata Ivanisvili
# Hostile audit A, N080.  Checks the chain of absolute constants of sections 5-8 of constructor_A.md
# for many values of c_0 and x: eta, B, L, n(x), |J| >= d(rho)+1, 2(n+1)/rho <= e^{3n}, j_0, the
# weights in Case S, the bookkeeping of the iteration, the passage from L_0 to log(2/mu(E)).
import math

def h(p):
    return p*math.log(math.e/p)

def solve_eta(target):
    """largest eta <= 1/16 with h(2 eta) <= target"""
    if h(1/8) <= target:
        return 1/16
    lo, hi = 0.0, 1/16
    for _ in range(200):
        mid = (lo+hi)/2
        if mid > 0 and h(2*mid) <= target:
            lo = mid
        else:
            hi = mid
    return lo

bad = 0
worst = {}
def rec(name, slack):
    global bad
    worst[name] = min(worst.get(name, float('inf')), slack)
    if slack < 0:
        bad += 1

for c0 in [1.0, 0.5, 0.1, 0.03, 0.01, 1e-3, 1e-4]:
    eta = solve_eta(c0/8)
    rec('eta>0', eta)
    rec('h(2eta)<=c0/8', c0/8-h(2*eta)+1e-15)
    B = 2*(1/c0+1)
    j0 = 0
    while 2**(j0/2) < 51/eta:
        j0 += 1
    g0 = 2.0**(-j0)
    rec('B>=4', B-4)
    for e in list(range(0, 60))+[100, 1000, 10**4, 10**6]:
        for frac in [0.0, 0.17, 0.5, 0.93]:
            logx = -(e+frac)                 # x = exp(logx)
            L = math.log(12)-logx
            n = math.ceil(B*L)
            rec('log L>0.8', math.log(L)-0.8)
            rec('n>=9', n-9)
            rec('BL<=n<=2BL', min(n-B*L+1e-9*n, 2*B*L-n))
            # rho=(x/2)exp(-h(2eta)(n+1)); log(6/rho)=L+h(2eta)(n+1)
            log6rho = L+h(2*eta)*(n+1)
            d_rho = math.floor(log6rho/c0)+1
            # |J| is an integer >= (1-2eta)(n+1)
            J = math.ceil((1-2*eta)*(n+1)-1e-12)
            rec('|J|>=d(rho)+1', J-(d_rho+1))
            # log(2(n+1)/rho) <= 3n ; log(1/rho)=log6rho-log6
            rec('log(2(n+1)/rho)<=3n', 3*n-(math.log(2*(n+1))+log6rho-math.log(6)))
            Mn = 4*n/(eta*g0)
            rec('n/(Mn g0)<=eta/4', eta/4-n/(Mn*g0)+1e-15)
            rec('4/(eta g0)>=1', 4/(eta*g0)-1)
    # Case S: factor 2^{(j+j0)/4}(1-2^{-1/4}) eta/8 >= 1 for all j>=j0
    for j in range(j0, j0+400):
        rec('case S factor>=1', 2**((j+j0)/4)*(1-2**-0.25)*eta/8-1)
    s = sum((1-2**-0.25)*2**(-(j-j0)/4) for j in range(j0, j0+4000))
    rec('weights sum=1', 1e-9-abs(s-1))
    # Case C gain: eta - 2*eta/8 - eta/4 >= eta/2
    rec('case C gain', eta-2*eta/8-eta/4-eta/2+1e-15)

rec('51(1-2^{-1/4})/8>1', 51*(1-2**-0.25)/8-1)
rec('(19/20)^2*7/8>=1/2', (19/20)**2*7/8-0.5)
rec('3 >= 2/log2 (case S: j<=3g)', 3-2/math.log(2))

# iteration: L_0<=3.6 y, log L_0<=2.3 max(1,log y), y>=log 2
k = 0
y = math.log(2)
while y < 1e12:
    L0 = y+math.log(6)
    rec('L0<=3.6y', (3.6*y-L0)/y)
    rec('log L0<=2.3max(1,log y)', 2.3*max(1, math.log(y))-math.log(L0))
    y *= 1.003

print('violations:', bad)
for k, v in worst.items():
    print(f'  {k:34s} minimal slack {v:.6g}')
