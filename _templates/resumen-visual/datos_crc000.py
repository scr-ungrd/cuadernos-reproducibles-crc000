import json,sys,pandas as pd
from pathlib import Path
# Fuente: archivo local o, por defecto, la tabla del ONI de la NOAA CPC (misma URL que notebooks/01_enos.ipynb).
URL_ONI='https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt'
o=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else URL_ONI,sep=r'\s+')
S=["DJF","JFM","FMA","MAM","AMJ","MJJ","JJA","JAS","ASO","SON","OND","NDJ"]
f=o.ANOM.apply(lambda a:'N' if a>=.5 else ('L' if a<=-.5 else '0'))
r=(f!=f.shift()).cumsum();L=f.groupby(r).transform('size');ep=(f!='0')&(L>=5)
o['f']=f;o['ep']=ep;o['r']=r
yrs=list(range(int(o.YR.min()),int(o.YR.max())+1))
M=[[None]*12 for _ in yrs]
for _,x in o.iterrows():
    M[int(x.YR)-yrs[0]][S.index(x.SEAS)]=[round(float(x.ANOM),2),x.f,int(bool(x.ep))]
eps=[]
for k,g in o[o.ep].groupby('r'):
    i=g.ANOM.abs().idxmax()
    eps.append([g.f.iloc[0],f'{g.SEAS.iloc[0]} {g.YR.iloc[0]}',f'{g.SEAS.iloc[-1]} {g.YR.iloc[-1]}',len(g),round(float(o.ANOM[i]),2)])
def tramo(a,b):
    s=o[o.YR.between(a,b)];return [[x.SEAS,int(x.YR),round(float(x.ANOM),2)] for _,x in s.iterrows()]
D=dict(y0=yrs[0],M=M,eps=eps,cnt={k:int(v) for k,v in f.value_counts().items()},
       ser=[round(float(v),2) for v in o.ANOM],sf=''.join(f),
       h=[[ '1997–1998',tramo(1997,1998)],['2010–2011',tramo(2010,2011)],['2015–2016',tramo(2015,2016)]],
       last=[[x.SEAS,int(x.YR),round(float(x.ANOM),2),x.f] for _,x in o.tail(12).iterrows()])
print(len(o),D['cnt'],'episodios',len(eps),sum(e[0]=='N' for e in eps),sum(e[0]=='L' for e in eps),'max',o.ANOM.max(),'last',D['last'][0],D['last'][-1])
s=json.dumps(D,separators=(',',':'),ensure_ascii=False);print('KB',len(s)/1024)
open(Path(__file__).resolve().parent/'datos'/'d000.json','w').write(s)
