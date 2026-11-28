import numpy as np
from scipy.optimize import linprog
def hJS(x): return 0.5*np.log(2*x/(1+x))
t=np.arange(-8,9,1.0); x=np.exp(t); n=len(t)
S=np.linspace(-1,0,401); A=np.exp(np.outer(S,t))
# c = cp - cm, cp,cm>=0, sum cp+cm <= 1
cobj=np.r_[hJS(x),-hJS(x)]
Aub=np.r_[np.c_[A,-A], np.ones((1,2*n))]; bub=np.r_[np.zeros(len(S)),1]
Aeq=np.c_[np.ones((1,n)),-np.ones((1,n))]
r=linprog(cobj,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=[0],bounds=[(0,None)]*(2*n),method='highs-ds')
c=r.x[:n]-r.x[n:]
print(r.fun); 
for ti,ci in zip(t,c):
    if abs(ci)>1e-12: print(ti,ci)
