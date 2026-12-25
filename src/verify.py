# Lower bounds, from the definition only: each set has size N+7, lies in [1,2N] and contains the
# pairwise sums of no six distinct integers. Run: python3 verify.py
def has6(A,N):
    A=set(A)
    # at most one b_i <= 0 and all b_i in (-2N, 2N)
    def ext(c,start):
        if len(c)==6: return True
        for x in range(start,2*N):
            if all(b+x in A for b in c) and ext(c+[x],x+1): return True
        return False
    return any(ext([b],b+1) for b in range(-2*N,2*N))
for N,S in {19:[1,2,3,4,5,7,9,11,12,14,16,18,22,23,24,25,26,29,30,32,33,34,35,36,37,38],
            20:[1,3,4,5,7,9,11,13,15,17,18,19,21,23,25,26,27,29,31,33,34,35,36,37,38,39,40]}.items():
    assert len(set(S))==N+7 and min(S)>=1 and max(S)<=2*N
    assert not has6(S,N)
    print('N=%d: avoiding set of size %d verified, so g_6(%d) >= 8'%(N,len(S),N))
assert has6(range(1,39),19)   # positive control
