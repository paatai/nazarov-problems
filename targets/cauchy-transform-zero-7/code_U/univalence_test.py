# Curated by Paata Ivanisvili
# Theorem U(a): the complement of P(Omega) and of Q(Omega) has area 0, and P, Q are injective.
# Test 1: area inside of the curve v -> P(0,v) = pi (1 - sum n |c_n|^2) must tend to 0.
# Test 2: multiplicity of P on {u > 0} at random points z: winding number of v -> P(u0,v) about z for small u0
#         (it is 1 for z outside, and 0 or 1 inside; the number of preimages in {u > u0} is 1 - winding number).
import numpy as np
from span_test import solve, comb_cantor, comb_geo, intervals_from_lengths, tau_table
rng=np.random.default_rng(1)
def curve(c,u,N,sgn=1):
    v=2*np.pi*np.arange(N)/N; q=np.exp(-(u+1j*v)); z=1/q; 
    for n in range(len(c),0,-1): pass
    # evaluate sum c_n q^n by FFT on the grid
    L=len(c); a=np.zeros(N,complex); 
    for n in range(1,min(L,N//2)+1): a[n]=c[n-1]*np.exp(-n*u)
    return z+np.fft.fft(a)
def winding(Z,z):
    w=Z-z; return np.rint(np.sum(np.angle(np.roll(w,-1)/w))/(2*np.pi)).astype(int)
for name,iv in (('Cantor 1/4',comb_cantor(9,0.25)),('Cantor 0.4',comb_cantor(12,0.4)),('geometric',intervals_from_lengths(comb_geo(0.5,40)))):
    for N in (1024,2048,4096):
        a1P,a1Q,s,cP,cQ=solve(N,iv); n=np.arange(1,N//2)
        areaP=np.pi*(1-np.sum(n*np.abs(cP)**2)); areaQ=np.pi*(1-np.sum(n*np.abs(cQ)**2))
        res=[]
        for c in (cP,cQ):
            Z=curve(c,0.02,16384); pts=(rng.uniform(-2.5,2.5,400)+1j*rng.uniform(-2.5,2.5,400))
            w=np.array([winding(Z,z) for z in pts]); res.append((w.min(),w.max(),np.mean(w==1)*25))
        print(f'{name:11s} N={N}: area(P)={areaP:.4f} area(Q)={areaQ:.4f}; winding numbers of P: {res[0][0]}..{res[0][1]}, of Q: {res[1][0]}..{res[1][1]}; area inside at u=0.02: {res[0][2]:.2f}, {res[1][2]:.2f}',flush=True)
