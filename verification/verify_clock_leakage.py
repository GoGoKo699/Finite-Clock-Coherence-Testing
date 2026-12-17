#!/usr/bin/env python3
"""Log-domain checks of the nearly charge-eigenstate clock exponent.

These finite calculations corroborate, rather than prove, the asymptotic law.
Requires numpy and scipy. No quantum state of size 2**n is materialized.
"""
import argparse
import json
from pathlib import Path
import numpy as np
import scipy
from scipy.special import gammaln, logsumexp, xlogy
from scipy.optimize import brentq

def theory(p, gamma):
    z=(1-p)**2+p*p
    p2=p*p/z
    C0=-np.log1p(-p)
    Cinf=-np.log(z)
    def a(x): return -x*np.log(p)-(1-x)*np.log1p(-p)
    def d(x): return xlogy(x,x/p)+xlogy(1-x,(1-x)/(1-p))
    g2=d(p2)
    if gamma<=g2:
        c=Cinf-gamma
    elif gamma>=C0:
        c=C0
    else:
        c=a(brentq(lambda x:d(x)-gamma, 0,p))
    xs=np.linspace(0.,1.,100001)
    cdirect=np.min(a(xs)+np.maximum(d(xs)-gamma,0))
    assert abs(c-cdirect)<2e-5,(c,cdirect)
    return c

def bins(n,p):
    k=np.arange(n+1)
    la=k*np.log(p)+(n-k)*np.log1p(-p)
    lb=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
    return la, lb

def log_convolve(lP, lw):
    q=np.full(len(lP)+len(lw)-1,-np.inf)
    for k,v in enumerate(lP):
        np.logaddexp(q[k:k+len(lw)],v+lw,out=q[k:k+len(lw)])
    return q

def logE_given(lw,la,lb):
    q=log_convolve(la+lb,lw)
    terms=[]
    for k,(a,b) in enumerate(zip(la,lb)):
        den=q[k:k+len(lw)]
        valid=np.isfinite(lw)&np.isfinite(den)
        terms.append(logsumexp(b+2*a+2*lw[valid]-den[valid]))
    return logsumexp(terms),q

def check_gaussian(n,p,gamma):
    # Any width omega(n) and polynomial bounded suffices in proof.
    M=int(np.ceil(4*n**1.5))
    j=np.arange(M+1,dtype=float); j0=M//2
    lv=-(j-j0)**2/(2*M)
    lv-=logsumexp(lv)
    logeps=-np.sqrt(n) if gamma==0 else -np.log(4)-gamma*n
    eps=np.exp(logeps)
    lp0=np.log1p(-eps)
    lw=logeps+lv
    lw[j0]=np.logaddexp(lw[j0],lp0)
    assert abs(logsumexp(lw))<1e-13
    la,lb=bins(n,p)
    le,q=logE_given(lw,la,lb)
    lev,qv=logE_given(lv,la,lb)
    lP=la+lb
    # Converse bound derived by retaining dominant charge terms.
    llo=2*lp0+logsumexp(lb+2*la-np.logaddexp(lP,logeps))
    # Direct upper decomposition of squares + inherited Gaussian.
    lhi=np.logaddexp(np.log(2)+2*lp0+logsumexp(lb+2*la-q[j0:j0+n+1]),np.log(2)+logeps+lev)
    assert llo<=le+1e-10<=lhi+2e-10,(n,p,gamma,llo,le,lhi)
    log_tail=np.logaddexp.reduce(np.delete(lw,j0))
    assert log_tail<=logeps+1e-12
    return -le/n,-llo/n,-lhi/n,theory(p,gamma),M

def random_profile_checks():
    rng=np.random.default_rng(19)
    for n in range(1,12):
        la,lb=bins(n,.19)
        for _ in range(5):
            M=rng.integers(1,20)
            j0=rng.integers(0,M+1)
            eps=rng.uniform(.01,.49)
            w=eps*rng.dirichlet(np.ones(M+1))
            w[j0]+=1-eps
            le,_=logE_given(np.log(w),la,lb)
            llo=2*np.log1p(-eps)+logsumexp(lb+2*la-np.logaddexp(la+lb,np.log(eps)))
            assert le+1e-12>=llo

def exact_sector_checks():
    rng=np.random.default_rng(72)
    for n in range(1,5):
        p=.23
        la,lb=bins(n,p)
        for M in range(1,6):
            w=rng.dirichlet(np.ones(M+1))
            lists=[[] for _ in range(n+M+1)]
            for x in range(2**n):
                k=x.bit_count()
                for j,prob in enumerate(w):
                    lists[k+j].append(np.exp(la[k])*prob)
            E=Pe=0.
            for entries in lists:
                raw=np.asarray(entries)
                q=np.sum(raw)
                if not q: continue
                v=np.sqrt(raw/q)
                d=v*v
                vals=np.linalg.eigvalsh(np.outer(v,v)-np.diag(d))
                Pe+=q*(.5-.25*np.sum(np.abs(vals)))
                E+=q*np.dot(d,d)
            le,_=logE_given(np.log(w),la,lb)
            assert abs(E-np.exp(le))<1e-12
            assert E/4-1e-12<=Pe<=E/2+1e-12

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,help="Write the JSON report here")
    args=parser.parse_args()
    random_profile_checks()
    exact_sector_checks()
    p=.25
    rows=[]
    # Keep n=384 at a moderate run cost; finite-n errors are expected.
    for n in (32,96,192,384):
        for gamma in (0.,.04,.15,.35):
            actual,ub,lb,c,M=check_gaussian(n,p,gamma)
            rows.append(dict(p=p,n=n,limiting_gamma=gamma,span=M,
                             projection_rate=actual,predicted_limit=c,
                             finite_converse_upper=ub,finite_construction_lower=lb))
    for p in (.03,.12,.25,.38,.49):
        for gamma in (0.,.01,.05,.15,.3,1.):
            theory(p,gamma)
    report={"numpy":np.__version__,"scipy":scipy.__version__,
            "random_profile_inequalities_checked":55,
            "direct_helstrom_checks":20,
            "rate_rows":rows,"status":"pass"}
    payload=json.dumps(report,indent=2,allow_nan=False)+"\n"
    if args.output:
        args.output.write_text(payload,encoding="utf-8")
    else:
        print(payload,end="")
if __name__=="__main__":
    main()
