"""Two-star fit to the Gaia DR4 epoch RVS spectra. Put the CSV files (RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS, DATA_STRUCTURE=DATAMODEL_STANDARD)
in rvs_NAME/ and run: python3 gaia_two_stars.py NAME, where NAME is LP754-8, 337134552 or 8474795."""
import numpy as np,glob,csv,os; from astropy.time import Time; from astropy.coordinates import SkyCoord,get_body_barycentric; import astropy.units as u
def bary(jd,ra,dec):  # Gaia sits 1% beyond Earth
    c=SkyCoord(ra,dec,unit="deg").cartesian.xyz.value; r=get_body_barycentric("earth",Time(jd,format="jd",scale="tdb"),ephemeris="builtin").xyz.to_value(u.au); return (r.T*1.01@c)*499.005/86400
def jd(tid,ra,dec,off=0.): t=2457023.5-0.0+ (np.asarray(tid)>>17)*204.8e-6/86400-1717.6256*.25+.2509+off; return t+bary(t,ra,dec)

import sys,glob,csv,numpy as np; from scipy.optimize import minimize
c=299792.458
S={"LP754-8":(299.4648,-10.8861,1.012696,2460803.71994),"444038472":(133.7182,9.5081,2.888924,2460262.17055),"8474795":(288.8384,-4.9569,4.57462,2459769.3119),"337134552":(34.0672,10.2183,.983124,2457000.9519)}
DV=4.
def load(k):
    ra,de,P,T0=S[k]; Y=[];W=[];tid=[]
    g=np.arange(np.log(846.2),np.log(869.8),DV/c)
    for f in sorted(glob.glob(f"rvs_{k}/*.csv")):
        R=list(csv.DictReader(open(f))); w=np.array([float(r["wavelength"]) for r in R]); y=np.array([float(r["flux"] or "nan") for r in R]); e=np.array([float(r["flux_error"] or "nan") for r in R]); q=np.isfinite(y)&np.isfinite(e)&(e>0)
        if q.mean()<.9: continue
        x=(w-858)/12; co=np.polyfit(x[q],y[q],3,w=1/e[q]); m=np.polyval(co,x); y=np.where(q,y/m,1); e=e/m; bad=abs(y-1)>6*np.nanmedian(e)+.9; y[bad]=1
        Y.append(np.interp(g,np.log(w),y)-1); W.append(1/np.nanmedian(e[q])**2); tid.append(int(R[0]["transit_id"]))
    Y=np.array(Y); Y-=Y.mean(1,keepdims=True); n=len(g); tp=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/60.); Y*=np.sin(tp*np.pi/2)**2
    t=jd(np.array(tid),ra,de); ph=((t-T0)/P)%1; d=np.minimum(ph,1-ph); d=np.minimum(d,abs(ph-.5)); return g,Y,np.array(W),t,ph,d
def setup(Y,W,lo=6,hi=None):
    n=Y.shape[1]; F=np.fft.rfft(Y,axis=1); k=np.arange(F.shape[1]); hi=hi or int(n*DV/22/1.); s=slice(lo,min(hi,len(k))); return F[:,s],2*np.pi*k[s]/n/DV,n
def chi(F,kk,W,v1,v2=None,ret=False):
    a=np.exp(-1j*np.outer(v1,kk)); w=W[:,None]; t0=(w*abs(F)**2).sum()
    if v2 is None: A=(w*F*a.conj()).sum(0)/W.sum(); return (t0-(abs(A)**2).sum()*W.sum())
    b=np.exp(-1j*np.outer(v2,kk)); Sw=W.sum(); G=(w*a.conj()*b).sum(0); p=(w*F*a.conj()).sum(0); q=(w*F*b.conj()).sum(0); lam=Sw*.02; D=(Sw+lam)**2-abs(G)**2; A=((Sw+lam)*p-G*q)/D; B=((Sw+lam)*q-G.conj()*p)/D
    if ret: return A,B
    R=F-A*a-B*b; return (w*abs(R)**2).sum()+lam*((abs(A)**2).sum()+(abs(B)**2).sum())
if __name__=="__main__":
    k=sys.argv[1]; g,Y,W,t,ph,d=load(k); ok=d>.02; Y,W,t,ph=Y[ok],W[ok],t[ok],ph[ok]; F,kk,n=setup(Y,W); N=2/n
    f=lambda K1,K2,dp,p=ph: chi(F,kk,W,K1*-np.sin(2*np.pi*(p+dp)),K2*np.sin(2*np.pi*(p+dp)))*N
    one=chi(F,kk,W,0*ph)*N; tot=(W[:,None]*abs(F)**2).sum()*N; print(k,"spectra",len(W),"S/N per point",np.sqrt(W).round(1)[:12],"years",((t.max()-t.min())/365.25).round(1)); print("signal",tot.round(0),"expected noise",2*F.size,"still star",one.round(0))
    Ks=np.arange(0,161,8.); 
    def best(p,full=False):
        gr=[(f(a,b,0,p),a,b) for a in Ks for b in Ks if b>=0]; gr.sort(); o=gr[0]
        r=minimize(lambda x:f(x[0],x[1],x[2],p),(o[1],o[2],0),method="Nelder-Mead",options=dict(initial_simplex=[(o[1],o[2],0),(o[1]+6,o[2],0),(o[1],o[2]+6,0),(o[1],o[2],.02)],maxiter=250)); return r.fun,r.x,gr
    b,x,gr=best(ph); print("TWO STARS: K1 %.1f K2 %.1f phase shift %.4f"%tuple(x),"fit",round(b,1),"gain over one still star",round(one-b,1)); print("grid top",[(round(one-a,1),p,q) for a,p,q in gr[:6]])
    lone=min((chi(F,kk,W,-K*np.sin(2*np.pi*ph))*N,K) for K in np.arange(-160,161,4.)); print("one moving star best gain",round(one-lone[0],1),"K",lone[1])
    rng=np.random.default_rng(0); nl=[]
    for _ in range(12): p=rng.permutation(ph); nl.append(one-min(f(a,b_,0,p) for a in Ks[::2] for b_ in Ks[::2]))
    print("scrambled gains",np.sort(np.round(nl,1))[-5:],"real on same coarse grid",round(one-min(f(a,b_,0) for a in Ks[::2] for b_ in Ks[::2]),1))
    # errors: redo with random halves of the spectra
    np.savez(f"sp_{k}.npz",x=x)
    h=1.; H=lambda i,s:f(*(x+np.eye(3)[i]*s)); print("formal errors",[round(float(1/np.sqrt(max((H(i,s)+H(i,-s)-2*b)/2/s**2,1e-12))*np.sqrt(b/2/F.size)),4) for i,s in((0,2),(1,2),(2,.004))])
