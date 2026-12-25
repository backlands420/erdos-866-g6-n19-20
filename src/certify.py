# g_6(N)<=8 for N=19,20: no A in [1,2N] with |A|>=N+8 avoids six integers.
# 1) collect violated-witness clauses with CaDiCaL (lazy loop); 2) re-solve the final CNF from scratch with Glucose4.
import sys,time,json
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
src=open('win.py').read().split("if __name__")[0]
src=src.replace("    it=0; res=None\n","    it=0; res=None\n    global BASE\n    BASE=(cnf,N)\n")
exec(src)
def windows(s,N,M,top):
    for st in range(0,2*N-2,2):
        prev=[]; L=2*N-st
        cap=max((M[n] for n in M if 2*n<=L),default=0)+1
        for j in range(1,L+1):
            x=st+j; w=min(j,cap); cur=list(range(top+1,top+w+1)); top+=w
            for c in range(w):
                if c<len(prev): s.add_clause([-prev[c],cur[c]])
                if c==0: s.add_clause([-x,cur[0]])
                elif c-1<len(prev): s.add_clause([-x,-prev[c-1],cur[c]])
            n=j//2
            if j%2==0 and n<N and n in M and M[n]<len(cur): s.add_clause([-cur[M[n]]])
            prev=cur
g=[2,3,4,5,5,6,7,7,7,8,8,8,8,8,8,8,8,8]   # n=1..18, proven before (also Erlbacher 2026)
M={n:n+v-1 for n,v in enumerate(g,1)}
for N in (19,20):
    T=time.time(); cls=[]; t=N+8
    assert run(6,N,M,t,cls) is None
    print('cadical UNSAT N',N,len(cls),round(time.time()-T),flush=True)
    T=time.time()
    cnf=CardEnc.atleast(lits=list(range(1,2*N+1)),bound=t,top_id=2*N,encoding=EncType.seqcounter)
    s=Solver(name='g4',bootstrap_with=cnf.clauses); windows(s,N,M,max(cnf.nv,2*N))
    for w in cls: s.add_clause([-v for v in w])
    assert s.solve() is False
    print('glucose4 UNSAT N',N,round(time.time()-T),flush=True)
    lb=run(6,N,M,N+7,[]); assert lb and not witnesses(lb,N,6,1)
    print('witness N',N,'size',len(lb),sorted(lb),flush=True)
    M[N]=N+7
