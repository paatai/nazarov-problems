/* Curated by Paata Ivanisvili : gain and loss of a finite system with exact collisions, nx positions, n velocities, m collisions */
void gl(int nx,int n,int m,const int*I,const int*S,const int*K,const int*L,const double*G,const double*F,double*g,double*lo){
  for(int a=0;a<nx*n;a++){g[a]=0;lo[a]=0;}
  for(int x=0;x<nx;x++){const double*f=F+(long)x*n;double*gg=g+(long)x*n;double*l=lo+(long)x*n;
    for(int c=0;c<m;c++){int i=I[c],s=S[c],k=K[c],r=L[c];double q=G[c]*f[k]*f[r],p=G[c]*f[i]*f[s];
      gg[i]+=q;gg[s]+=q;gg[k]+=p;gg[r]+=p;l[i]+=G[c]*f[s];l[s]+=G[c]*f[i];l[k]+=G[c]*f[r];l[r]+=G[c]*f[k];}}}
void bld(int n,const int*ix,const int*ie,const int*idx,int wx,int we,int*cnt,int*O,int cap){int c=0;
  for(int i=0;i<n;i++)for(int s=i;s<n;s++)for(int k=0;k<n;k++){int a=ix[i]+ix[s]-ix[k],b=ie[i]+ie[s]-ie[k];if(a<0||b<0||a>=wx||b>=we)continue;int l=idx[a*we+b];
    if(l<k)continue;if(k<i||(k==i&&l<=s))continue;if(c<cap){O[4*c]=i;O[4*c+1]=s;O[4*c+2]=k;O[4*c+3]=l;}c++;}*cnt=c;}
