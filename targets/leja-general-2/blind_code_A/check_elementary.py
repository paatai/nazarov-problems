# Curated by Paata Ivanisvili
# Random tests of the elementary inequalities (Lemmas 11, 11'', 12) of blind_reconstruction_A.md
import numpy as np
rng = np.random.default_rng(1)
def L(x): return np.log(np.abs(x))
N = 400000
a = np.exp(rng.uniform(-6,6,N)); b = np.exp(rng.uniform(-6,6,N))
wa = b/(a+b); wb = a/(a+b)
# Lemma 11 (i)
u = b*np.exp(rng.uniform(np.log(0.8),8,N))
phi = wa*L(u+a)+wb*L(u-b)-L(u)
print('11(i)  max phi for u>=4b/5      :', phi.max())
# Lemma 11 (ii)
u = b*np.exp(rng.uniform(-12,np.log(0.8),N))
phi = wa*L(u+a)+wb*L(u-b)-L(u)
print('11(ii) max phi-1-2log(b/u)      :', (phi-1-2*np.log(b/u)).max())
# Lemma 11 (iii)
D = np.exp(rng.uniform(-8,8,N)); th = rng.uniform(0,2*np.pi,N); x = D*np.exp(1j*th)
c = wa*L(x+a)+wb*L(x-b)-L(x); m=np.minimum(a,b); M=np.maximum(a,b)
print('11(iii) max c/bound             :', (c/((2*m/D)*np.minimum(1,4*M/D))).max())
# Lemma 11'' with theta_* = 1/20
th = rng.uniform(-1/20,1/20,N); D = b*np.exp(rng.uniform(np.log(0.8),8,N)); x = D*np.exp(1j*th)
c = wa*L(x+a)+wb*L(x-b)-L(x)
print("11'' max cost, angle<=1/20      :", c.max())
# Lemma 12: c_v <= -c' h/u
for om in [0.3,1.0,np.pi/2,2.5,3.0]:
    P = np.exp(np.linspace(-20,20,400001))
    cp = 1-(np.log(1-2*P*np.cos(om)+P**2)/(2*P)).max()
    al = a; be = b; w1 = be/(al+be); w2 = al/(al+be); h = al*be/(al+be)
    u = be*np.exp(rng.uniform(np.log(0.8),8,N))
    x = u; ap = al*np.exp(1j*om)
    c = w1*L(ap-x)+w2*L(be-x)-L(x)
    print('12 omega=%.2f c\'=%.3f max(c+c\'h/u)*u/h: %.2e' % (om,cp,((c+cp*h/u)*u/h).max()))
