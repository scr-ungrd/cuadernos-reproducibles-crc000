import json,numpy as np,pandas as pd,requests
from shapely.geometry import shape,box
from pathlib import Path
S=str(Path(__file__).resolve().parent/'datos')+'/'
b=pd.read_csv('data/usgs_catalogo_m3_2000-2026-11-16.csv')
b=b.dropna(subset=['mag','depth','latitude','longitude'])
b['t']=pd.to_datetime(b.time,utc=True,format='ISO8601'); b['anio']=b.t.dt.year
print('base n',len(b),'2026',(b.anio==2026).sum(),'max',b.mag.max())
# GR igual que el cuaderno
mags=b.mag.values; bs=.1
bins=np.round(np.arange(mags.min(),mags.max()+bs,bs),2); cnt,ed=np.histogram(mags,bins=bins); cen=ed[:-1]+bs/2
mcc=cen[np.argmax(cnt)]; mc=np.round(mcc+bs/2,1); sel=mags[mags>=mc-1e-9]
bml=np.log10(np.e)/(sel.mean()-(mc-bs/2)); se=bml/np.sqrt(len(sel))
mac=cen[cen>=mcc]; ac=np.array([(sel>=m).sum() for m in mac]); ok=ac>0
p=np.polyfit(mac[ok],np.log10(ac[ok]),1)
print('Mc',mc,'n',len(sel),'b',round(bml,3),'±',round(se,3),'bls',round(-p[0],2))
gr=dict(m=[round(float(x),2) for x in mac[ok]],n=[int(x) for x in ac[ok]],b=round(float(bml),2),bls=round(float(-p[0]),2),a=round(float(p[1]),3))
# clases
sup=(b.depth<=70).mean()*100; it=((b.depth>70)&(b.depth<=300)).mean()*100; print('sup',round(sup,1),'int',round(it,1))
hist=np.histogram(b.depth.clip(0,440),bins=np.arange(0,460,20))[0].tolist()
anual=b.anio.value_counts().reindex(range(2000,2027),fill_value=0).tolist()
# ampliado
a=pd.read_csv('data/usgs_catalogo_ampliado_1900-2026-11-16.csv')
ta=pd.to_datetime(a.time,utc=True,format='ISO8601'); a['anio']=ta.dt.year
a=a[a.longitude.between(-84,-66)&a.latitude.between(-5,16)].dropna(subset=['mag','latitude','longitude'])
n=pd.read_csv('data/noaa_sismos_significativos_colombia-2026-11-16.csv')
nh=n[n.year<1900].dropna(subset=['latitude','longitude','eqMagnitude']); nh=nh[nh.longitude.between(-84,-66)&nh.latitude.between(-5,16)]
tot=len(a)+len(nh); print('ampliado usgs',len(a),'noaa hist',len(nh),'cat',tot,'post1973 %',round((a.anio>=1973).sum()/tot*100,1))
yrs=range(1973,2027)
todos=a.anio.value_counts().reindex(yrs,fill_value=0).tolist(); m45=a[a.mag>=4.5].anio.value_counts().reindex(yrs,fill_value=0)
print('m45 media 1973-2025',round(m45.loc[1973:2025].mean(),1))
# cortes por franjas (prof<=200, lon -79.5..-71)
cs={}
for k,(lo,hi) in {'buc':(6.3,7.3),'occ':(4.3,5.7)}.items():
  s=a[a.latitude.between(lo,hi)&a.longitude.between(-79.5,-71)&(a.depth<=200)&a.depth.notna()]
  s=s.sort_values('mag',ascending=False).head(700)
  cs[k]=[[round(x,2),round(y,1),round(m,1)] for x,y,m in zip(s.longitude,s.depth,s.mag)]
  print(k,len(s))
# mapa: rejilla del catálogo base, caja 82-65 O, 5 S-13 N
LO,HI,LA,LB=-82,-65,-5,13; nx,ny=48,51
ix=((b.longitude-LO)/(HI-LO)*nx).astype(int).clip(0,nx-1); iy=((LB-b.latitude)/(LB-LA)*ny).astype(int).clip(0,ny-1)
g=b.assign(ix=ix,iy=iy).groupby(['iy','ix']).agg(n=('mag','size'),p=('depth','median'))
cn=[[None]*nx for _ in range(ny)]; pm=[[None]*nx for _ in range(ny)]
for (j,i),r in g.iterrows(): cn[j][i]=int(r.n); pm[j][i]=round(float(r.p))
big=b[b.mag>=7].sort_values('mag',ascending=False)
bigs=[[round((x-LO)/(HI-LO),4),round((LB-y)/(LB-LA),4),round(m,1),t.strftime('%Y-%m-%d'),pl,round(d)] for x,y,m,t,pl,d in zip(big.longitude,big.latitude,big.mag,big.t,big.place,big.depth)]
# contornos Natural Earth (dominio público), recortados y simplificados
u="https://raw.githubusercontent.com/nvkelso/natural-earth-vector/9380cca83db5f9aef52d5e762765100745f84b27/geojson/ne_50m_admin_0_countries.geojson"
fs=requests.get(u,timeout=120).json()['features']; bx=box(LO,LA,HI,LB); lines=[]
for f in fs:
  gm=shape(f['geometry']).intersection(bx)
  if gm.is_empty: continue
  col=f['properties']['ADMIN']=='Colombia'
  gm=gm.simplify(.06)
  polys=getattr(gm,'geoms',[gm])
  for pg in polys:
    if pg.geom_type!='Polygon' or pg.area<.05: continue
    lines.append([1 if col else 0,[[round((x-LO)/(HI-LO),3),round((LB-y)/(LB-LA),3)] for x,y in pg.exterior.coords]])
c=json.load(open('ficha_sismica_cordoba.json'))
D=dict(cn=cn,pm=pm,big=bigs,ln=lines,anual=anual,gr=gr,hist=hist,y73=list(yrs),todos=todos,m45=m45.tolist(),cs=cs,ret=c['retorno_anios'],cor=dict(n=c['n_en_radio'],b=c['b'],be=c['b_error']))
s=json.dumps(D,separators=(',',':'),ensure_ascii=False); print('KB',len(s)/1024,'big',len(bigs),'lines',len(lines))
open(S+'d003.json','w').write(s)
