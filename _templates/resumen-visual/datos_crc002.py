import json, numpy as np, pandas as pd
from pyproj import Transformer
d=np.load('notebooks/output/resultados.npz')
H,z,m,t,e,rec=d['H'],d['z'],d['maxeta'],d['tarr'],d['eta0'],d['rec']
ny,nx=H.shape; B=18; gy,gx=int(np.ceil(ny/B)),int(np.ceil(nx/B))
def blk(a,j,i): return a[j*B:(j+1)*B,i*B:(i+1)*B]
mx,ar,e0,land=[],[],[],[]
for j in range(gy):
  rm,ra,re,rl=[],[],[],[]
  for i in range(gx):
    h=blk(H,j,i); zz=blk(z,j,i); s=h>=10
    lf=(zz>0).mean(); rl.append(1 if lf>=.5 else 0)
    if s.sum()==0 or lf>=.5: rm.append(None); ra.append(None)
    else:
      rm.append(round(float(blk(m,j,i)[s].max()),2))
      tt=blk(t,j,i)[s]; tt=tt[tt<6600]
      ra.append(round(float(tt.min())/60,1) if tt.size else None)
    ee=blk(e,j,i); k=np.nanargmax(np.abs(ee)); v=float(ee.flat[k]); re.append(round(v,2) if abs(v)>=.05 else 0)
  mx.append(rm); ar.append(ra); e0.append(re); land.append(rl)
est=pd.read_csv('notebooks/output/estaciones.csv'); obs=pd.read_csv('data/observaciones_1979.csv')
pts=[]
for _,r in est[est.estado=='ok'].iterrows():
  if r.estacion=='Vuelta Larga': continue
  nm='Guapi y Vuelta Larga' if r.estacion=='Guapi' else r.estacion
  k=list(est.estacion).index(r.estacion)
  pts.append([round((r.col+.5)/nx,4),round((r.fila+.5)/ny,4),nm])
tr=Transformer.from_crs(4326,32617,always_xy=True); x,y=tr.transform(-79.386,1.584)
epi=[round((x-float(d['x0']))/float(d['dx'])/nx,4),round((float(d['y0'])-y)/float(d['dx'])/ny,4)]
# perfiles por la fila de Tumaco
row=577; prof=[round(float(v)) for v in z[row,::6]]
jr=np.unravel_index(np.nanargmax(e),e.shape)[0]; pe=[round(float(v),2) for v in e[jr,::6]]
ser=[round(float(v),2) for v in rec[::20,0]]
D=dict(mx=mx,ar=ar,e0=e0,land=land,pts=pts,epi=epi,prof=prof,pe=pe,pe_row_lat=None,ser=ser,dxp=6*450/1000)
print('grid',gy,gx,'eta0 row',jr,'pe min/max',min(pe),max(pe),'prof min',min(prof),'tumaco col',601/6)
print('maxmx',max(v for r in mx for v in r if v is not None),'epi',epi,'pts',pts)
s=json.dumps(D,separators=(',',':'));print('KB',len(s)/1024)
from pathlib import Path
open(Path(__file__).resolve().parent/'datos'/'d002.json','w').write(s)
