# Curated by Paata Ivanisvili
import re
src=open('fix.py').read().split("for t in (0.5")[0]; exec(src)
for t,lT in ((0.5,60),(0.75,60),(0.7,60),(0.6,60)):
    u=float('inf') if t==0.5 else (1-t)/(2*t-1); out=[]
    for R in (40,60,80,100,120,140,160,200,260,320,400):
        it,a,b=run(lT,2,4,R,t); out.append((R,int(a)))
    print("t",t,"log2 T",lT,"u",u,"(1+2u)log2 T =",(1+2*u)*lT if t!=0.5 else "inf","; (range R, S solid up to 2^a):",out)
