"""Stricter fit that uses the LP 754-8 pattern. Run gaia_two_stars.py for LP754-8 first, then: python3 gaia_template_fit.py 8474795 LP754-8 0"""
import sys; from gaia_two_stars import *; from scipy.optimize import nnls
k,tk,three=sys.argv[1],sys.argv[2],int(sys.argv[3]); g,Y,W,t,ph,d=load(k); ok=d>.02; Y,W,t,ph=Y[ok],W[ok],t[ok],ph[ok]; F,kk,n=setup(Y,W); N=2/n
g2,Y2,W2,t2,p2,d2=load(tk); q=d2>.02; F2,_,_=setup(Y2[q],W2[q]); x=np.load(f"sp_{tk}.npz")["x"]; A,B=chi(F2,kk,W2[q],-x[0]*np.sin(2*np.pi*(p2[q]+x[2])),x[1]*np.sin(2*np.pi*(p2[q]+x[2])),True); T=A*np.exp(-.5*(kk*8)**2); T/=np.sqrt((abs(T)**2).sum())
U=np.arange(-330,331,3.); CC=np.array([(F*T.conj()*np.exp(1j*u*kk)).sum(1).real for u in U]).T  # match of each spectrum at each speed
AC=np.array([(abs(T)**2*np.exp(1j*u*kk)).sum().real for u in np.arange(-660,661,3.)]); ac=lambda v:np.interp(v,np.arange(-660,661,3.),AC)
cc=lambda v:np.array([np.interp(vi,U,c) for vi,c in zip(v,CC)])
def gain(G,K1,K2,p,c3=None):
    s=np.sin(2*np.pi*p); V=[G-K1*s,G+K2*s]+([0*s+(G if c3 is None else c3)] if three else []); m=len(V); H=np.array([[ (W*ac(V[i]-V[j])).sum() for j in range(m)] for i in range(m)]); b=np.array([(W*cc(v)).sum() for v in V]); L=np.linalg.cholesky(H+1e-9*np.eye(m)*H[0,0]); a,r=nnls(L.T,np.linalg.solve(L,b)); return (2*a@b-a@H@a)*N,a
st=[((W*c).sum()**2/W.sum()*N if (W*c).sum()>0 else 0) for c in CC.T]; i=int(np.argmax(st)); print(k,"pattern",tk,"still star: gain",round(st[i],1),"at",U[i]); g0=U[i]
def scan(p,st_=8):
    Gs=np.arange(g0-24,g0+25,8) if not three else np.arange(g0-40,g0+41,10); best=(0,)
    for G in Gs:
        for a in np.arange(20,125,st_):
            for b in np.arange(20,125,st_):
                q,amp=gain(G,a,b,p,g0 if three else None)
                if q>best[0]: best=(q,G,a,b,amp)
    return best
b=scan(ph); r=minimize(lambda x:-gain(x[0],x[1],x[2],ph,g0 if three else None)[0],b[1:4],method="Nelder-Mead"); amp=gain(*r.x,ph,g0 if three else None)[1]; P=S[k][2]; K1,K2=r.x[1:]; print(" best: extra gain over still star",round(-r.fun-st[i],1),"gamma,K1,K2",r.x.round(1),"light shares",(amp/amp.sum()).round(2)," masses",round(1.0361e-7*(K1+K2)**2*K2*P,3),round(1.0361e-7*(K1+K2)**2*K1*P,3))
rng=np.random.default_rng(1); z=[scan(rng.permutation(ph),15)[0]-st[i] for _ in range(14)]; print(" scrambled",np.sort(np.round(z,1))[-6:],"| real on that grid",round(scan(ph,15)[0]-st[i],1))
