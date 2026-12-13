# Rainbow ASEP on a closed segment of n sites: bond (i,i+1) swaps at rate 1 if colour(i) < colour(i+1)
# (stronger = smaller colour moves right), else at rate tau. Check P(pi_t = w) = P(pi_t = w^{-1}) for all w,
# t-coefficients up to order 5, symbolic tau (inversion symmetry; Hecke anti-involution T_w -> T_{w^{-1}}).
import sympy as sp, itertools
tau=sp.symbols('tau')
def inv(w):
    r=[0]*len(w)
    for i,c in enumerate(w): r[c]=i
    return tuple(r)
for n in (3,4,5):
    dist={tuple(range(n)):sp.Integer(1)}; ok=True
    for order in range(1,6):
        nd={}
        for w,v in dist.items():
            for i in range(n-1):
                r=1 if w[i]<w[i+1] else tau
                w2=list(w); w2[i],w2[i+1]=w2[i+1],w2[i]; w2=tuple(w2)
                nd[w2]=nd.get(w2,0)+r*v; nd[w]=nd.get(w,0)-r*v
        dist={w:sp.expand(v) for w,v in nd.items() if sp.expand(v)!=0}
        for w,v in dist.items():
            if sp.expand(v-dist.get(inv(w),0))!=0: ok=False
    print('n',n,'inversion symmetry to order t^5:',ok)
