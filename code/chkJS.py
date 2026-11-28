from mpmath import mp, mpf, exp, log, findroot, diff
mp.dps=30
t=[-8,-5,1,8]; c=[mpf('-0.1042'),mpf('0.2924'),mpf('-0.3958'),mpf('0.2076')]
print('sum c',sum(c))
F=lambda s: sum(ci*exp(s*ti) for ci,ti in zip(c,t))
N=20000; mx=max(F(-1+mpf(k)/N) for k in range(N+1)); print('max F on [-1,0] grid',mx, 'F(0)',F(0),'F(-1)',F(-1))
h=lambda x: log(2*x/(1+x))/2
print('sum c h', sum(ci*h(exp(ti)) for ci,ti in zip(c,t)))
from mpmath import iv
iv.dps=30
ci=[iv.mpf(str(x)) for x in ['-0.1042','0.2924','-0.3958','0.2076']]
def Fi(a,b):
    s=iv.mpf([a,b]); return sum(cc*iv.exp(s*tt) for cc,tt in zip(ci,t))
M=4000; a=mpf(-1); ok=True; b0=mpf('-0.02')
for k in range(M):
    lo=a+(b0-a)*k/M; hi=a+(b0-a)*(k+1)/M
    v=Fi(lo,hi)
    if not (v.b<0): ok=False; print('fail',lo,hi,v); break
print('interval check F<0 on [-1,-0.02]:',ok)
Fp=sum(x*y for x,y in zip(c,t)); F2=sum(abs(x)*y*y for x,y in zip(c,t)); print("F'(0)",Fp,"|F''|<=",F2,"root-free radius",2*Fp/F2)
F2b=sum(abs(x)*y*y*exp(mpf('0.02')*abs(y)) for x,y in zip(c,t)); print("|F''| on [-0.02,0] <=",F2b,"radius",2*Fp/F2b)
