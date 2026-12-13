import sympy as sp
X,Y,tau=sp.symbols('X Y tau')
eta=lambda Z:(Z-1)/(Z-tau)
f=lambda a,b:1+tau*a*b-(1+tau)*a
# pair factor: eta-side (e_b-e_a)/f(e_a,e_b)  vs  X-side (X_a-X_b)/(X_a-tau X_b)
print(sp.factor((eta(Y)-eta(X))/f(eta(X),eta(Y))), '| target', (X-Y)/(X-tau*Y))
eps=lambda e:1/e+tau*e-1-tau
h=(1-tau)**2*X/((X-1)*(X-tau))
print('eps-h:',sp.simplify(eps(eta(X))-h))
# measure: d eta/((1-eta)(1-tau eta)) vs dX/((1-tau)X)
e=eta(X); print('measure ratio:',sp.simplify(sp.diff(e,X)/((1-e)*(1-tau*e))/(1/((1-tau)*X))))
