"""Rerun of one ECOSTRESS scene with the released, half-corrected and corrected model (essay ES.22). Kept as run.

usage: python rerun_scene.py <june|august|coast|mexico>

Needs, beside this file: `files/` with the scene's GeoTIFF layers from NASA LP DAAC (free Earthdata login), `old/` and `new/`
with the PMJPL source of versions 1.7.0 and 1.11.0, tmin.json and tminb.json (GEOS-5 FP T2MMIN around each scene), and the packages
PM-JPL depends on. The layers are Ta, RH, Rn (ETAUX), LST, EmisWB, height, cloud, water (LSTE), NDVI, albedo (STARS), and
PMJPLdaily, ETdaily, STICJPLdaily, BESSJPLdaily, PTJPLSMdaily (JET).
"""
import sys,os,types,functools,datetime,warnings,logging,json,glob
warnings.filterwarnings("ignore"); logging.disable(50); S=os.path.dirname(os.path.abspath(__file__))
KEY=sys.argv[1]; CFG={"june":("20260611T203503","13TDE","old"),"august":("20260820T171304","13TDE","old"),"coast":("20260520T202322","17RMQ","old"),"mexico":("20191127T210815","14QMG","new")}
d,tile,ver=CFG[KEY]; sys.path.insert(0,f"{S}/{ver}")
import numpy as np, rasters as rt, PMJPL.model as M
from scipy.interpolate import RegularGridInterpolator as R
assert f"/{ver}/" in M.__file__.replace("\\","/"); print(KEY,d,"PM-JPL",open(f"{S}/{ver}/PMJPL/version.py").read().strip()[:60] if os.path.exists(f"{S}/{ver}/PMJPL/version.py") else ver)
def L(k):
    t=d[:8] if k in("NDVI","albedo") else d; f=[x for x in glob.glob(S+"/files/*_"+k+".tif") if t in x and tile in x]; assert len(f)==1,(k,f); return rt.Raster.open(f[0])
I={k:L(k) for k in "Ta RH Rn LST EmisWB height NDVI albedo".split()}; g=I["Ta"].geometry; T=datetime.datetime.strptime(d,"%Y%m%dT%H%M%S")
h0=T.replace(minute=0,second=0)-datetime.timedelta(hours=T.hour%3); h1=h0+datetime.timedelta(hours=3); w=(T-h0).total_seconds()/10800
if KEY in("june","august"):
    J=json.load(open(S+"/tmin.json")); A=[np.array(J[f"{h:%Y-%m-%d %H:%M} t2mmin"]) for h in(h0,h1)]; la,lo=39.25,-106.5625
else:
    J=json.load(open(S+"/tminb.json")); q=[J[f"{h:%Y-%m-%d %H:%M} t2mmin"] for h in(h0,h1)]; A=[np.array(x["A"]) for x in q]; la,lo=q[0]["lat0"],q[0]["lon0"]
n=len(A[0]); TM=R((la+.25*np.arange(n),lo+.3125*np.arange(n)),A[0]*(1-w)+A[1]*w)((np.array(g.lat),np.array(g.lon))); print("Tmin",np.round([np.nanmin(TM),np.nanmax(TM)],2))
wrong=M.calculate_surface_pressure
def right(e,t): return 101325.0*(1.0-0.0065*e/(t+273.15))**(9.807/(0.0065*287.0))
def GAM(Ta,RH,Ps):  # the gamma PM-JPL itself computes, as in model.py, with the pressure given
    cap={}; f=M.calculate_gamma
    class Stop(Exception): pass
    def grab(*x,**k): cap["g"]=f(*x,**k); raise Stop
    el={"elevation_km":I["height"]/1000.0} if ver=="old" else {"elevation_m":I["height"]}
    M.calculate_gamma=grab
    try: M.PMJPL(geometry=g,time_UTC=T,ST_C=I["LST"]-273.15,emissivity=I["EmisWB"],NDVI=I["NDVI"],albedo=I["albedo"],Ta_C=Ta,RH=RH,Ps_Pa=Ps,Rn_Wm2=I["Rn"],Tmin_C=rt.Raster(np.float32(TM),geometry=g),GEOS5FP_connection=object(),upscale_to_daylight=True,**el)
    except Stop: pass
    finally: M.calculate_gamma=f
    q=np.array(cap["g"]); print("  package gamma Pa/K",np.round(np.nanpercentile(q,[1,50,99]),2)); return cap["g"]
names=[n for n,f in vars(M).items() if isinstance(f,types.FunctionType) and "gamma_Pa" in f.__code__.co_varnames[:f.__code__.co_argcount]]; assert len(names)==4,names
keep={n:getattr(M,n) for n in names}
def run(press,gamma):
    Ps=right(I["height"],I["Ta"]) if press else wrong(elevation_m=I["height"],Ta_C=I["Ta"])
    if gamma:
        G=GAM(I["Ta"],I["RH"],Ps)
        for n in names: setattr(M,n,functools.partial(keep[n],gamma_Pa=G))
    el={"elevation_km":I["height"]/1000.0} if ver=="old" else {"elevation_m":I["height"]}
    try: r=M.PMJPL(geometry=g,time_UTC=T,ST_C=I["LST"]-273.15,emissivity=I["EmisWB"],NDVI=I["NDVI"],albedo=I["albedo"],Ta_C=I["Ta"],RH=I["RH"],Ps_Pa=Ps,Rn_Wm2=I["Rn"],Tmin_C=rt.Raster(np.float32(TM),geometry=g),GEOS5FP_connection=object(),upscale_to_daylight=True,**el)
    finally:
        for n in names: setattr(M,n,keep[n])
    return np.array(r["ET_daylight_kg"]).copy(),np.array(Ps)
X={}
for l,a,b in(("released",0,0),("pressure",1,0),("both",1,1),("gamma only",0,1)): X[l],P=run(a,b); print("  Ps hPa",l,np.round(np.nanpercentile(P,[1,50,99])/100))
D={k:np.array(L(k)).astype(float) for k in("PMJPLdaily","ETdaily","STICJPLdaily","BESSJPLdaily","PTJPLSMdaily","cloud","water")}; H=np.array(I["height"])
k=(D["cloud"]==0)&(D["water"]==0)&np.isfinite(H)
for x in list(X.values())+[D[c] for c in("PMJPLdaily","ETdaily")]: k&=np.isfinite(x)
print("clear land pixels",k.sum(),"height",np.round(np.percentile(H[k],[1,50,99])))
e=np.abs(X["released"]-D["PMJPLdaily"])[k]; print(f"released vs delivered PMJPLdaily: max {e.max():.6f} mean {e.mean():.7f}; share over 0.001: {100*(e>1e-3).mean():.3f}%")
for l in("pressure","both","gamma only"): print(f"  {l:10s} PMJPL total {100*(X[l][k].sum()/X['released'][k].sum()-1):+.2f}%")
def med(pm):
    with warnings.catch_warnings(): warnings.simplefilter("ignore"); return np.nanmedian([D["PTJPLSMdaily"],D["BESSJPLdaily"],pm,D["STICJPLdaily"]],axis=0)
m0=med(D["PMJPLdaily"]); u=np.abs(m0-D["ETdaily"])[k]; print(f"median of four vs delivered ETdaily: max {u.max():.6f} within .001 {100*(u<1e-3).mean():.2f}%")
st=np.array([D[c] for c in("PTJPLSMdaily","BESSJPLdaily","STICJPLdaily")]); lo=(D["PMJPLdaily"]<=np.nanmin(st,axis=0)); hi=(D["PMJPLdaily"]>=np.nanmax(st,axis=0)); print(f"PM-JPL lowest at {100*lo[k].mean():.1f}%, highest at {100*hi[k].mean():.1f}% of pixels; medians",{c:round(float(np.nanmedian(D[c][k])),2) for c in("PMJPLdaily","STICJPLdaily","BESSJPLdaily","PTJPLSMdaily","ETdaily")})
E={l:med(X[l]) for l in X}
for l in("pressure","both"):
    dd=(E[l]-E["released"])[k]; print(f"  {l:9s} ETdaily total {100*(E[l][k].sum()/E['released'][k].sum()-1):+.2f}%; unchanged (<0.01) at {100*(abs(dd)<.01).mean():.1f}%; drop over 10% at {100*(dd<-.1*E['released'][k]).mean():.1f}%")
for a,b in((-50,100),(100,1500),(1500,2000),(2000,2500),(2500,3000),(3000,3500),(3500,6000)):
    z=k&(H>=a)&(H<b)
    if z.sum()>500: print(f"  {a:5d}-{b:<5d} n {z.sum():8d} PMJPL {100*(X['both'][z].sum()/X['released'][z].sum()-1):+6.1f}%  ETdaily {100*(E['both'][z].sum()/E['released'][z].sum()-1):+6.1f}%  lowest {100*lo[z].mean():.0f}%")
np.savez_compressed(f"{S}/res_{KEY}.npz",H=H.astype("f4"),k=k,pm0=D["PMJPLdaily"].astype("f4"),pm1=X["both"].astype("f4"),et0=D["ETdaily"].astype("f4"),et1=E["both"].astype("f4"),lst=np.array(I["LST"]).astype("f4"),ndvi=np.array(I["NDVI"]).astype("f4"),ta=np.array(I["Ta"]).astype("f4"))
