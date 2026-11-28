import numpy as np
from scipy.optimize import linprog
def hJS(x): return 0.5*np.log(2*x/(1+x))
def hTri(x): return 1-4/(1+x)**2   # f=(x-1)^2/(x+1): f' = ((x-1)(x+3))/(x+1)^2 = 1-4/(x+1)^2
for name,h in [("JS",hJS),("triangular",hTri)]:
    for T in [3,6,10]:
        t=np.linspace(-T,T,121); x=np.exp(t)
        S=np.linspace(-1,0,201)
        A=np.exp(np.outer(S,t))
        r=linprog(h(x),A_ub=A,b_ub=np.zeros(len(S)),A_eq=np.ones((1,len(t))),b_eq=[0],bounds=[(-1,1)]*len(t),method='highs')
        c=r.x; sup=np.where(np.abs(c)>1e-9)[0]
        print(name,T,r.fun,len(sup))
        if name=="JS" and T==6:
            np.save('lpJS_c.npy',np.c_[t[sup],c[sup]])
