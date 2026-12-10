// FOUR TURNS AROUND ONE SINGLET (w61, 2026-12-10). At bead p the chain from p on is turned by U,B,I,S (identity = the singlet).
// Depth 1: every bead x 4.  Depth 2: every pair of beads x 4 x 4.  Segment: beads i<j on one lattice line, interior turned
// by the 3 isometries that fix that line (180 about it + the 2 mirrors containing it). Ring 32x4x4, wrap-aware.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 300
static const int L[3]={32,4,4};
static int H[N], P0[N][3], B0[N][3], occ[512];
static const int T[4][3]={{1,-1,-1},{-1,1,1},{-1,-1,-1},{1,1,-1}}; // U B I S (diagonal sign flips)
static const char *TN="UBIS";
static int idx(int*p){return (p[0]*4+p[1])*4+p[2];}
static int wrap(int v,int l){v%=l;return v<0?v+l:v;}
static int score(int P[N][3]){ // -1 if illegal
  memset(occ,-1,sizeof occ);
  for(int i=0;i<N;i++){int k=idx(P[i]);if(occ[k]>=0)return -1;occ[k]=i;}
  int c=0;
  for(int i=0;i<N;i++){if(!H[i])continue;
    for(int a=0;a<3;a++)for(int s=-1;s<=1;s+=2){int q[3]={P[i][0],P[i][1],P[i][2]};q[a]=wrap(q[a]+s,L[a]);
      int j=occ[idx(q)];if(j>i&&H[j]&&j!=i+1)c++;}}
  return c;}
static void build(int Bd[N][3],int P[N][3]){for(int a=0;a<3;a++)P[0][a]=P0[0][a];
  for(int i=1;i<N;i++)for(int a=0;a<3;a++)P[i][a]=wrap(P[i-1][a]+Bd[i-1][a],L[a]);}

#define CAP 30000
static unsigned long long hset[1<<17]; static int (*Q)[N][3];
static unsigned long long hsh(int P[N][3]){unsigned long long h=1469598103934665603ULL;for(int i=0;i<N;i++)h=(h^idx(P[i]))*1099511628211ULL;return h|1;}
static int seen(unsigned long long h){unsigned m=(1<<17)-1,k=h&m;while(hset[k]){if(hset[k]==h)return 1;k=(k+1)&m;}hset[k]=h;return 0;}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r");char hs[N+2];if(fscanf(f,"%s",hs)!=1)return 1;for(int i=0;i<N;i++){H[i]=hs[i]=='H';for(int a=0;a<3;a++)if(fscanf(f,"%d",&P0[i][a])!=1)return 1;}fclose(f);
  int floor_=atoi(argv[2]); Q=malloc(sizeof(int[N][3])*(long)CAP); int qh=0,qt=0; static int sc[CAP];
  memcpy(Q[qt],P0,sizeof P0);sc[qt]=score(P0);seen(hsh(P0));qt++;
  int cnt[N+1];memset(cnt,0,sizeof cnt);cnt[sc[0]]++;int best=sc[0];long evals=0;
  static int Bd[N][3],P[N][3],C[N][3];
  while(qh<qt&&qt<CAP){memcpy(C,Q[qh],sizeof C);qh++;
    int Bc[N][3];for(int i=0;i<N-1;i++)for(int a=0;a<3;a++){int d=wrap(C[i+1][a]-C[i][a],L[a]);if(d==L[a]-1)d=-1;Bc[i][a]=d;}
    for(int mv=0;mv<2&&qt<CAP;mv++){
     if(mv==0){for(int p=1;p<N-1&&qt<CAP;p++)for(int t=0;t<4&&qt<CAP;t++){ // p=1..: p=0 is a turn of the whole fold
      for(int i=0;i<N-1;i++)for(int a=0;a<3;a++)Bd[i][a]=i>=p?Bc[i][a]*T[t][a]:Bc[i][a];
      for(int a=0;a<3;a++)P[0][a]=C[0][a];for(int i=1;i<N;i++)for(int a=0;a<3;a++)P[i][a]=wrap(P[i-1][a]+Bd[i-1][a],L[a]);
      int s=score(P);evals++;if(s>=floor_&&!seen(hsh(P))){memcpy(Q[qt],P,sizeof P);sc[qt]=s;qt++;cnt[s]++;if(s>best){best=s;FILE*o=fopen("beat.txt","w");for(int i=0;i<N;i++)fprintf(o,"%d %d %d\n",P[i][0],P[i][1],P[i][2]);fclose(o);}}}}
     else{for(int i=0;i<N;i++)for(int j=i+2;j<N&&qt<CAP;j++){int same=0,ax=-1;for(int a=0;a<3;a++){if(C[i][a]==C[j][a])same++;else ax=a;}
      if(same!=2)continue;int o[2],n=0;for(int a=0;a<3;a++)if(a!=ax)o[n++]=a;
      for(int k=0;k<3&&qt<CAP;k++){memcpy(P,C,sizeof P);for(int m=i+1;m<j;m++)for(int q=0;q<2;q++)if(k==0||k==q+1)P[m][o[q]]=wrap(2*C[i][o[q]]-C[m][o[q]],L[o[q]]);
       int s=score(P);evals++;if(s>=floor_&&!seen(hsh(P))){memcpy(Q[qt],P,sizeof P);sc[qt]=s;qt++;cnt[s]++;if(s>best){best=s;FILE*o2=fopen("beat.txt","w");for(int i2=0;i2<N;i2++)fprintf(o2,"%d %d %d\n",P[i2][0],P[i2][1],P[i2][2]);fclose(o2);}}}}}}}
  printf("WALK floor %d: folds %d expanded %d evals %ld best %d | ",floor_,qt,qh,evals,best);for(int s=N;s>=floor_;s--)if(cnt[s])printf(" %d:%d",s,cnt[s]);printf("%s\n",qh>=qt?"  (ran out: level ground closed)":"  (hit cap)");return 0;}
