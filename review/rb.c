/* Referee's own brute force for PC-90609 (written from the problem statement, not from code/).
   Letters: color a in 0..s-1 -> up u_a = 2a, down d_a = 2a+1.  Site 0 is the MOST significant digit.
   Edges (cyclic sites i, i+1, i+2):
     hop   (u_a d_a x) <-> (x u_a d_a)   [generated from both sides explicitly]
     recol (u_a d_a)   <-> (u_b d_b), b != a
   Mark: neighbouring (u_a, d_b), a != b, cyclically.
   Usage: ./rb s N [labelcheck(0/1)]
   Output: components, mark-free components; with labelcheck=1 also checks the proof.md Section-5 label
   (implemented here from the text): constant on components, distinct across components, and the
   Prop. 7 mark-free prediction per component. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint32_t *par;
static inline uint32_t fnd(uint32_t x){ while(par[x]!=x){ par[x]=par[par[x]]; x=par[x]; } return x; }
static inline void uni(uint32_t a, uint32_t b){ a=fnd(a); b=fnd(b); if(a==b) return; if(a<b) par[b]=a; else par[a]=b; }

static int s, N, L;
static uint64_t pw[40];

static inline int isup(int c){ return (c&1)==0; }
static inline int color(int c){ return c>>1; }

static uint64_t encw(const int *w){ uint64_t c=0; for(int i=0;i<N;i++) c=c*L+w[i]; return c; }

/* label per proof.md Section 5, computed with the O(N) stack method described there */
#define TAG(t) ((uint64_t)(t)<<60)
static uint64_t label_of(const int *w, uint64_t code, int *pred_free){
  int ss[40], sl[40], top=0, W=0;
  for(int i=0;i<N;i++){
    if(top>0 && isup(sl[top-1]) && w[i]==sl[top-1]+1){ top--; }
    else { ss[top]=i; sl[top]=w[i]; top++; }
  }
  int lo=0, hi=top-1;
  while(hi-lo>=1 && isup(sl[hi]) && sl[lo]==sl[hi]+1){ hi--; lo++; W++; }
  int l = hi-lo+1; if(l<0) l=0;
  int m = (N-l)/2;
  if(m==0){
    int fr=1; for(int i=0;i<N;i++){ int a=w[i], b=w[(i+1)%N]; if(isup(a)&&!isup(b)) fr=0; }
    *pred_free=fr; return TAG(0)|code;
  }
  int nup=0; for(int k=lo;k<=hi;k++) if(isup(sl[k])) nup++;
  *pred_free = (l==0) || nup==0 || nup==l;
  if(N%2==1){
    uint64_t best=UINT64_MAX;
    for(int r=0;r<l;r++){ uint64_t c=0; for(int k=0;k<l;k++) c=c*L+sl[lo+(r+k)%l]; if(c<best) best=c; }
    return TAG(1)|((uint64_t)l<<54)|best;
  }
  if(l==0) return TAG(3)|(uint64_t)(W&1);
  int k0=-1; for(int k=0;k<l;k++) if(ss[lo+k]%2==0){ k0=k; break; }
  if(k0<0){ fprintf(stderr,"no even survivor?!\n"); exit(2); }
  uint64_t best=UINT64_MAX;
  for(int r=k0;r<k0+l;r+=2){ uint64_t c=0; for(int k=0;k<l;k++) c=c*L+sl[lo+(r+k)%l]; if(c<best) best=c; }
  return TAG(2)|((uint64_t)l<<54)|best;
}

static int cmpu64(const void *a, const void *b){ uint64_t x=*(const uint64_t*)a, y=*(const uint64_t*)b; return x<y?-1:x>y; }

int main(int argc, char **argv){
  s=atoi(argv[1]); N=atoi(argv[2]); int lc = argc>3 ? atoi(argv[3]) : 0; L=2*s;
  uint64_t nw=1; for(int i=0;i<N;i++) nw*=L;
  if(nw >= (1ULL<<32)) { fprintf(stderr,"too big\n"); return 1; }
  for(int i=0;i<N;i++){ pw[i]=1; for(int k=i+1;k<N;k++) pw[i]*=L; } /* weight of site i */
  par=malloc(sizeof(uint32_t)*nw); if(!par){ fprintf(stderr,"oom\n"); return 1; }
  for(uint64_t c=0;c<nw;c++) par[c]=(uint32_t)c;
  uint8_t *mk = calloc((nw+7)/8,1);
  int w[40];
  for(uint64_t c=0;c<nw;c++){
    uint64_t t=c; for(int i=N-1;i>=0;i--){ w[i]=t%L; t/=L; }
    for(int i=0;i<N;i++){
      int j=(i+1)%N, k=(i+2)%N;
      int a=w[i], b=w[j], x=w[k];
      if(isup(a) && !isup(b) && color(a)!=color(b)) mk[c>>3] |= (uint8_t)(1u<<(c&7));
      if(isup(a) && b==a+1){
        /* recolor */
        for(int col=0; col<s; col++) if(col!=color(a)){
          uint64_t c2 = c + (uint64_t)(2*col - a)*pw[i] + (uint64_t)(2*col+1 - b)*pw[j];
          uni((uint32_t)c,(uint32_t)c2);
        }
        /* hop forward: (a b x) at (i,j,k) -> (x a b) */
        { int w2[40]; memcpy(w2,w,sizeof(int)*N); w2[i]=x; w2[j]=a; w2[k]=b; uni((uint32_t)c,(uint32_t)encw(w2)); }
      }
      if(isup(b) && x==b+1){
        /* hop backward: (y b x) at (i,j,k) with peak at (j,k) -> (b x y) */
        int w2[40]; memcpy(w2,w,sizeof(int)*N); w2[i]=b; w2[j]=x; w2[k]=a; uni((uint32_t)c,(uint32_t)encw(w2));
      }
    }
  }
  /* marks per root */
  uint8_t *cm = calloc((nw+7)/8,1);
  uint64_t ncomp=0, nfree=0;
  for(uint64_t c=0;c<nw;c++) if(mk[c>>3]&(1u<<(c&7))){ uint32_t r=fnd((uint32_t)c); cm[r>>3]|=(uint8_t)(1u<<(r&7)); }
  for(uint64_t c=0;c<nw;c++) if(par[c]==c){ ncomp++; if(!(cm[c>>3]&(1u<<(c&7)))) nfree++; }
  printf("s=%d N=%d words=%llu components=%llu markfree=%llu", s, N, (unsigned long long)nw, (unsigned long long)ncomp, (unsigned long long)nfree);
  if(lc){
    uint64_t *rl = malloc(sizeof(uint64_t)*nw); if(!rl){ fprintf(stderr,"oom rl\n"); return 1; }
    memset(rl, 0xff, sizeof(uint64_t)*nw);
    uint64_t bad_const=0, bad_pred=0;
    for(uint64_t c=0;c<nw;c++){
      uint64_t t=c; for(int i=N-1;i>=0;i--){ w[i]=t%L; t/=L; }
      int pf; uint64_t lab = label_of(w, c, &pf);
      uint32_t r=fnd((uint32_t)c);
      if(rl[r]==UINT64_MAX) rl[r]=lab; else if(rl[r]!=lab){ if(bad_const<3) fprintf(stderr,"label not constant: word %llu\n",(unsigned long long)c); bad_const++; }
      int truefree = !(cm[r>>3]&(1u<<(r&7)));
      if(pf!=truefree){ if(bad_pred<3) fprintf(stderr,"Prop7 prediction wrong: word %llu\n",(unsigned long long)c); bad_pred++; }
    }
    uint64_t *lab = malloc(sizeof(uint64_t)*ncomp); uint64_t n=0;
    for(uint64_t c=0;c<nw;c++) if(par[c]==c) lab[n++]=rl[c];
    qsort(lab, n, sizeof(uint64_t), cmpu64);
    uint64_t nd = n?1:0; for(uint64_t i=1;i<n;i++) if(lab[i]!=lab[i-1]) nd++;
    printf(" | labelcheck: const_violations=%llu distinct_labels=%llu (=components? %s) prop7_mismatch=%llu",
      (unsigned long long)bad_const, (unsigned long long)nd, nd==ncomp?"yes":"NO", (unsigned long long)bad_pred);
    free(lab); free(rl);
  }
  printf("\n");
  return 0;
}
