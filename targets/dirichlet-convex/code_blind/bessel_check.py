"""Check |r(z)| <= 0.6/z for z>=1 where J1(z)=sqrt(2/(pi z))(cos(z-3pi/4)+r(z)), and sup sqrt(z)|J1(z)|."""
import numpy as np
from scipy import special
z = np.concatenate([np.linspace(1, 50, 200001), np.linspace(50, 5000, 400001)])
r = special.j1(z) * np.sqrt(np.pi * z / 2) - np.cos(z - 0.75 * np.pi)
print("max z|r(z)| on [1,5000]:", np.max(np.abs(r) * z))
zz = np.linspace(1e-6, 2000, 4000001)
print("sup sqrt(z)|J1(z)| on (0,2000]:", np.max(np.sqrt(zz) * np.abs(special.j1(zz))), " sqrt(2/pi)=", np.sqrt(2 / np.pi))
print("|J1(z)|<=z/2 check:", bool(np.all(np.abs(special.j1(zz)) <= zz / 2 + 1e-15)))
