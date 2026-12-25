import sys,time,json
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
exec(open('lazy.py').read().split('def run(')[0])
def run(k,N,M,t,cls):
    # exists avoiding A in [1,2N] with |A|>=t ? M[n]=proven max for n<N
    cnf=CardEnc.atleast(lits=list(range(1,2*N+1)),bound=t,top_id=2*N,encoding=EncType.kmtotalizer)
    s=Solver(name='cd153',bootstrap_with=cnf.clauses)
    top=max(cnf.nv,2*N)
    for st in range(0,2*N-2,2):
        prev=[]; 
        L=2*N-st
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
    for w in cls: s.add_clause([-v for v in w])
    it=0; res=None
    while s.solve():
        m=[v for v in s.get_model()[:2*N] if v>0]; assert len(m)>=t
        W=witnesses(m,N,k,800); it+=1
        if not W: res=m; break
        for w in W: s.add_clause([-v for v in w]); cls.append(w)
    s.delete(); return res
if __name__=='__main__':
    k=int(sys.argv[1]); hi=int(sys.argv[2]); M={}; sets={}; cls=[]
    for N in range(1,hi+1):
        T=time.time()
        # lower bound: previous set shifted / extended
        t=M.get(N-1,1)
        best=run(k,N,M,t,cls)
        assert best is not None,(N,t)
        while True:
            r=run(k,N,M,len(best)+1,cls) if len(best)<2*N else None
            if r is None: break
            best=r
        M[N]=len(best); sets[N]=best
        assert not witnesses(best,N,k,1)
        print(k,N,'max',M[N],'g',M[N]+1-N,'cls',len(cls),round(time.time()-T,1),flush=True)
        json.dump(sets,open('sets%d.json'%k,'w'))
