"""Outer billiard about K_delta maps bd K to itself: polygons, corners, segments (referee 1)."""
import numpy as np
from check_flot import clip_area,tfun,area,sq,hexa,L,S
def dist_bd(P,z):
    Q=np.roll(P,-1,0); d=Q-P; u=np.clip(((z-P)*d).sum(1)/(d*d).sum(1),0,1); return np.linalg.norm(P+u[:,None]*d-z,axis=1).min()
for P,name in ((sq,'square'),(hexa,'hexagon'),(L,'lens'),(S,'stadium')):
    for D in (.15,.4):
        A=area(P); worst=0
        for ph in np.linspace(0,2*np.pi,80,endpoint=False)+.0071:
            e=np.array([np.cos(ph),np.sin(ph)]);e1=np.array([-e[1],e[0]]); d=1e-5
            t0,tp,tm=[tfun(P,ph+k*d,D*A) for k in (0,1,-1)]
            y=t0*e+(tp-tm)/(2*d)*e1; _,en=clip_area(P,e,t0)
            z=min(en,key=lambda q:q@e1)      # Gamma to the left of the ray from z in direction e1
            worst=max(worst,dist_bd(P,2*y-z))
        print('outer billiard about K_delta, K=%-8s D=%.2f: dist(T(z),bd K)<=%.1e'%(name,D,worst))
