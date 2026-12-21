"""Finite checks of the Gaussian relative-phase alignment theorem.

Direct binary-word matrices independently test the symmetric reduction,
and finite witnesses test the converse and sector projector bounds.
"""
import argparse
import json
from math import comb, log
from pathlib import Path

import numpy as np
import scipy
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
from scipy.special import logsumexp, xlogy
from scipy.stats import binom

SEED = 83037
ATOL = 3e-12


def signal_pair(n, p, variance):
    k = np.arange(n + 1)
    a = p**k * (1-p)**(n-k)
    P = np.array([comb(n, int(j)) for j in k]) * a
    rho = np.outer(np.sqrt(P), np.sqrt(P))*np.exp(
        -variance*(k[:,None]-k[None,:])**2/2)
    return k,a,P,rho


def binary_error(rho,b):
    # The null complement of the alternative's symmetric space can be rejected.
    eig,U = eigh(rho-np.diag(b))
    pos,neg = U[:,eig>0],U[:,eig<=0]
    fp = np.sum(abs(pos)**2*b[:,None])
    fn = np.trace(neg.conj().T@rho@neg).real
    return float((fp+fn)/2)


def clock_sector(n,p,variance,w,s):
    k,a,P,rho = signal_pair(n,p,variance)
    keep = (s-k>=0) & (s-k<len(w))
    k0 = k[keep]
    weight = w[s-k0]
    d = np.sqrt(weight)
    q = float(P[keep]@weight)
    return k0,q,d[:,None]*rho[np.ix_(keep,keep)]*d[None,:],a[keep]*weight


def full_word_error(n,p,variance,w):
    k = np.array([z.bit_count() for z in range(2**n)])
    a = p**k*(1-p)**(n-k)
    e = 0.
    for s in range(n+len(w)):
        keep = (s-k>=0) & (s-k<len(w))
        if not np.any(keep):
            continue
        k0 = k[keep]
        b = a[keep]*w[s-k0]
        rho = np.outer(np.sqrt(b),np.sqrt(b))*np.exp(
            -variance*(k0[:,None]-k0[None,:])**2/2)
        e += binary_error(rho,b)
    return e


def symmetric_clock_error(n,p,variance,w):
    e = 0.
    for s in range(n+len(w)):
        k,_,rho,b = clock_sector(n,p,variance,w,s)
        if len(k):
            e += binary_error(rho,b)
    return e


def rotated_basis(n,p):
    # Build the rotation independently in the product-word space.
    k = np.array([z.bit_count() for z in range(2**n)])
    D = np.zeros((2**n,n+1))
    for j in range(n+1):
        D[k==j,j] = 1/np.sqrt(comb(n,j))
    U = np.array([[np.sqrt(1-p),-np.sqrt(p)],
                  [np.sqrt(p),np.sqrt(1-p)]])
    T = np.array([[1.]])
    for _ in range(n):
        T = np.kron(T,U)
    R = D.T@T@D
    assert np.allclose(R.T@R,np.eye(n+1),atol=ATOL)
    return R


def divergence(x,p):
    return float(xlogy(x,x/p)+xlogy(1-x,(1-x)/(1-p)))


def J(p,lam,t):
    f = lambda x: divergence(x,p)+lam*(x-t)**2
    res = minimize_scalar(f,bounds=(0,1),method='bounded',
                          options={'xatol':1e-13})
    return min(res.fun,f(0),f(1))


def run():
    rng = np.random.default_rng(SEED)
    report = {'seed':SEED,'numpy':np.__version__,'scipy':scipy.__version__}
    psd_min,margin,count = 0.,1.,0
    for n in [1,2,4,8,12,16]:
        for p in [.15,.3,.45,.5,.7]:
            for lam in [0.,.05,.2,1.,4.,100.]:
                k,b,P,rho = signal_pair(n,p,lam/n)
                e = binary_error(rho,b)
                p2 = p*p/((1-p)**2+p*p)
                for a in {0,n,round(n*p),round(n*p2)}:
                    v = np.sqrt(P)*np.exp(-lam/n*(k-a)**2/2)
                    psd_min = min(psd_min,float(eigh(rho-np.outer(v,v),
                                                     eigvals_only=True)[0]))
                    bound = float(np.dot(v*v,b)/(4*max(np.dot(v,v),b.max())))
                    assert e+ATOL>=bound
                    margin = min(margin,e-bound)
                    count += 1
                assert e<=.5*b.sum()+ATOL
                if p==.5:
                    assert e+ATOL>=((1-p)**2+p*p)**n/4
    assert psd_min>=-ATOL
    report.update(rank_one_witness_cases=count,minimum_psd_eigenvalue=psd_min,
                  minimum_witness_margin=margin)

    residual,count = 0.,0
    for n in [1,2,3,4]:
        for p in [.2,.5,.8]:
            for variance in [0.,.07,.5,10.]:
                w = rng.uniform(.1,1.,size=int(rng.integers(1,5))); w/=w.sum()
                full = full_word_error(n,p,variance,w)
                sym = symmetric_clock_error(n,p,variance,w)
                residual = max(residual,abs(full-sym))
                count += 1
                assert sym+ATOL>=symmetric_clock_error(n,p,0.,w)
                assert sym<=symmetric_clock_error(n,p,variance,np.array([1.]))+ATOL
    assert residual<=ATOL
    report.update(full_word_sector_cases=count,maximum_sector_error_residual=residual)

    count,margin = 0,1.
    for n in [2,3,5,7]:
        for p in [.18,.3,.45]:
            for variance in [.001,.04,.3]:
                k,a,P,rho = signal_pair(n,p,variance)
                R = rotated_basis(n,p)
                L = n+4
                w = np.exp(-(np.arange(L+1)-L/2)**2/(2*L)); w/=w.sum()
                for r in sorted({0,1,n//2,n}):
                    V = R[:,:r+1]
                    Pi = V@V.T
                    fp0 = float(np.sum(a*np.diag(Pi)))
                    fn0 = float(np.trace(rho@(np.eye(n+1)-Pi)))
                    assert fp0<=binom.cdf(r,n,1-((1-p)**2+p*p))+ATOL
                    fp,fn,total = 0.,0.,0.
                    for s in range(n+L+1):
                        k0,q,rho_s,b_s = clock_sector(n,p,variance,w,s)
                        total += q
                        if len(k0)!=n+1:
                            fn += q
                            continue
                        d = np.sqrt(w[s-k0])
                        cond = d.max()/d.min()
                        W,_ = np.linalg.qr(d[:,None]*V)
                        Pi_s = W@W.T
                        fp_s = float(np.sum(b_s*np.diag(Pi_s)))
                        fn_s = float(np.trace(rho_s@(np.eye(n+1)-Pi_s)))
                        assert fp_s<=q*cond**4*fp0+ATOL
                        assert fn_s<=q*cond**2*fn0+ATOL
                        margin = min(margin,q*cond**4*fp0-fp_s,
                                     q*cond**2*fn0-fn_s)
                        fp+=fp_s; fn+=fn_s; count+=1
                    assert abs(total-1.)<=ATOL
                    assert (fp+fn)/2+ATOL>=symmetric_clock_error(n,p,variance,w)
    report.update(finite_subspace_sector_cases=count,
                  minimum_reweighting_bound_margin=margin)

    variances = [0.,.01,.5,2.,20.]
    obtained = [symmetric_clock_error(1,.25,v,np.array([.5,.5])) for v in variances]
    expected = [.5-np.sqrt(3)/16*np.exp(-v/2) for v in variances]
    residual = float(np.max(np.abs(np.array(obtained)-expected)))
    assert residual<=ATOL
    report['one_copy_formula_residual'] = residual

    p=.25; Z=(1-p)**2+p*p; p2=p*p/Z; C0=-log(1-p); Cinf=-log(Z)
    examples=[]
    for lam in [.01,.1,1.,10.,100.]:
        jp=J(p,lam,p2)
        assert 0<jp<=divergence(p2,p)+ATOL<C0 and J(p2,lam,p2)<=ATOL
        n=2048; k=np.arange(n+1); a=round(n*p2)
        logq=logsumexp(binom.logpmf(k,n,p)-lam/n*(k-a)**2)
        lognum=n*log(Z)+logsumexp(binom.logpmf(k,n,p2)-lam/n*(k-a)**2)
        upper=-(lognum-log(4)-max(logq,n*log(1-p)))/n
        examples.append({'lambda':lam,'J_p_at_p2':jp,'critical_upper_rate':Cinf-jp,
                         'finite_n':n,'finite_witness_upper_rate':float(upper)})
    report['critical_converse_examples']=examples
    report['clock_free_exponent']=C0
    report['aligned_unrestricted_exponent']=Cinf
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    text=json.dumps(run(),indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    else:
        print(text,end='')
