import sys,time,random
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
def witnesses(A,N,k,limit):
    M=2*N; O=2*M+2
    a=0
    for v in A: a|=1<<v
    nb={}
    def N_(b):  # bitmask (offset O) of x>b with b+x in A
        m=nb.get(b)
        if m is None:
            m=(a<<(O-b)) >> (O+b+1) << (O+b+1); nb[b]=m
        return m
    out=set()
    def ext(c,cand):
        need=k-len(c)
        while cand:
            if bin(cand).count('1')<need: return False
            low=cand&-cand; cand^=low; x=low.bit_length()-1-O
            if need==1:
                c2=c+[x]; out.add(frozenset(c2[i]+c2[j] for i in range(k) for j in range(i+1,k))); return True
            if ext(c+[x],cand&N_(x)): return True   # one witness per branch
        return False
    pairs=[(b1,s-b1) for s in A for b1 in range(s-M,(s+1)//2)]
    random.shuffle(pairs)
    for b1,b2 in pairs:
        if b2<1: continue
        ext([b1,b2],N_(b1)&N_(b2))
        if len(out)>=limit: break
    return out
def run(k,N,start,verbose=False):
    t=start; best=None; cls=[]; it=0
    while t<=2*N:
        s=Solver(name='cd153',bootstrap_with=CardEnc.atleast(lits=list(range(1,2*N+1)),bound=t,top_id=2*N,encoding=EncType.kmtotalizer).clauses)
        for w in cls: s.add_clause([-v for v in w])
        found=False
        while s.solve():
            m=[v for v in s.get_model()[:2*N] if v>0]; assert len(m)>=t
            W=witnesses(m,N,k,600); it+=1
            if not W: found=True; break
            for w in W: s.add_clause([-v for v in w]); cls.append(w)
            if verbose and it%200==0: print('..it',it,'t',t,'cls',len(cls),flush=True)
        s.delete()
        if not found: break
        best=m; t=len(m)+1
    return t-1,best,len(cls)
if __name__=='__main__':
    k=int(sys.argv[1]); lo=int(sys.argv[2]); hi=int(sys.argv[3])
    for N in range(lo,hi+1):
        T=time.time(); mx,best,nc=run(k,N,N,verbose=True)
        assert not witnesses(best,N,k,1)
        print(k,N,'max',mx,'g',mx+1-N,'cls',nc,'odd_missing',[v for v in range(1,2*N,2) if v not in best],'evens',[v for v in best if v%2==0],round(time.time()-T,1),flush=True)
