import itertools, sympy as sp
tau,p,q,c0=sp.symbols('tau p q c0')
def run(L,k,side,hole,sg):
    etas=list(itertools.product([0,1],repeat=L))
    xs=list(itertools.combinations(range(L),k))
    def D(e,x):
        v=1
        for xi in x:
            occ = e[xi] if not hole else 1-e[xi]
            if not occ: return 0
            v*=tau**(sg*(sum(e[xi+1:]) if side=="R" else sum(e[:xi])))
        return v
    def Lgen(e,x):
        s=0
        for z in range(L-1):
            a,b=e[z],e[z+1]
            if a==1 and b==0: r=1
            elif a==0 and b==1: r=tau
            else: continue
            e2=list(e); e2[z],e2[z+1]=b,a
            s+=r*(D(tuple(e2),x)-D(e,x))
        return s
    def Ldual(e,x):
        s=0
        for i,xi in enumerate(x):
            for dz,r in ((1,p),(-1,q)):
                y=xi+dz
                if 0<=y<L and y not in x:
                    x2=tuple(sorted(x[:i]+(y,)+x[i+1:]))
                    s+=r*(D(e,x2)-D(e,x))
        return s
    eqs=[sp.expand(Lgen(e,x)-Ldual(e,x)) for e in etas for x in xs]
    eqs=[E for E in eqs if E!=0]
    return sp.solve(eqs,[p,q],dict=True)
for side in 'RL':
  for hole in (0,1):
    for sg in (1,-1):
      print(side,'hole' if hole else 'particle','sg',sg,run(5,2,side,hole,sg))
# Result: (p,q)=(tau,1) for (R,hole,+1) and (L,hole,-1); the latter is the same duality
# (left count = conserved total - right count). No ASEP dual for the particle variants.
