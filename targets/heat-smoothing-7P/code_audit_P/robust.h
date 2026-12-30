// Curated by Paata Ivanisvili
#pragma once
#include "core.h"
#include "unsafeq.h"
// robust second difference: global maxima at s-h,s,s+h with many starts and cross starts
static D robustD(Prob&p,D s,D h,int st,D*wbest=nullptr,D*Mv=nullptr){D sg[3]={s-h,s,s+h};D M[3];vector<vector<D>>W(3,vector<D>(p.n));for(int t=0;t<3;t++){p.setP(sg[t]);M[t]=p.glob(st,W[t].data());}
 for(int r=0;r<2;r++)for(int t=0;t<3;t++){p.setP(sg[t]);D w[MX];D m=p.glob(st/4,w,&W);if(m>M[t]){M[t]=m;W[t].assign(w,w+p.n);}}
 if(wbest)for(int i=0;i<p.n;i++)wbest[i]=W[1][i];if(Mv)for(int t=0;t<3;t++)Mv[t]=M[t];p.setP(s);return (M[0]+M[2]-2*M[1])/(h*h);}
