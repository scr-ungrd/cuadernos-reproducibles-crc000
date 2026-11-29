PAGE = dict(
    code='CRC002',
    badge='CRC002 · Resumen visual',
    h4='La ola llega a Tumaco en unos 22 minutos; su altura depende de una fuente supuesta',
    map_block="""<div class="tl" data-i="m"><div class="mp"><div class="fg" id="crcd-map"><canvas></canvas><svg></svg></div>
    <div><div class="lb">Elevación máxima del mar</div><div class="tx">Modelo no lineal, 110 min, celdas de 10 m de profundidad o más. Pasa el cursor por el mapa.</div>
    <div class="sg" role="group" aria-label="Capa del mapa"><button data-l="mx" aria-pressed="true">Ola máx.</button><button data-l="ar" aria-pressed="false">Arribo</button><button data-l="e0" aria-pressed="false">Fuente</button></div>
    <div class="nt" id="crcd-leg"></div><div class="nt" style="margin-top:6px"><span class="tg" style="margin:0">No es un mapa de amenaza</span> Malla de 450 m: no resuelve las islas de Tumaco.</div></div></div></div>""",
    flow_text='Cuatro fuentes, seis fases; la sensibilidad repite el modelo con otra fuente y otra malla.',
    doi='10.5281/zenodo.24322477',
)

MAP_JS = r"""
/* Mapa: rejilla de unos 8 km (bloques de 18 × 18 celdas de 450 m); norte arriba, oeste a la izquierda */
const ny=D.mx.length,nx=D.mx[0].length;
const ARR=['#9e1f1a','#d8572a','#f39a4c','#fcc88a','#fff1d6'],DIV=['#0a2f5c','#0279b0','#e9eef5','#f39a4c','#9e1f1a'];
const e0c=v=>ramp(DIV,v<0?.5+v/1.3*.5:.5+v/3.1*.5);
const mapEl=$('crcd-map'),cv=mapEl.querySelector('canvas'),ms=mapEl.querySelector('svg');let layer='mx',geo=null;
function cellCol(j,i){const L=D.land[j][i];
  if(layer==='mx'){const v=D.mx[j][i];return v==null?(L?'land':null):ramp(HEAT,Math.sqrt(Math.min(v,4)/4));}
  if(layer==='ar'){const v=D.ar[j][i];return v==null?(L?'land':null):ramp(ARR,Math.min(v,110)/110);}
  const v=D.e0[j][i];return Math.abs(v)<.05?(L?'land':null):e0c(v);}
function drawMap(p){const W=mapEl.clientWidth,H=mapEl.clientHeight,dpr=devicePixelRatio||1,cs=Math.min(W/nx,H/ny),ox=(W-cs*nx)/2,oy=(H-cs*ny)/2;geo={cs,ox,oy};
  cv.width=W*dpr;cv.height=H*dpr;const c=cv.getContext('2d');c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,W,H);const xs=ease(p)*nx,ln=css('--line'),la=css('--land');
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const k=cellCol(j,i);if(!k)continue;c.fillStyle=k==='land'?la:(i<xs?k:ln);c.fillRect(ox+i*cs,oy+j*cs,cs+.5,cs+.5);}
  if(p<1){c.fillStyle='#0279b0';c.fillRect(ox+xs*cs-1,oy,2.5,ny*cs);}
  const q=ease(p*1.4-.3);let s=D.pts.map((t,k)=>`<g data-s="${k}" opacity="${q}"><circle cx="${ox+t[0]*nx*cs}" cy="${oy+t[1]*ny*cs}" r="9" fill="transparent"/><circle cx="${ox+t[0]*nx*cs}" cy="${oy+t[1]*ny*cs}" r="${k?3.5:5}" fill="${k?'#14213d':'#fff'}" stroke="${k?'#fff':'#14213d'}" stroke-width="${k?1.2:2.2}"/></g>`).join('');
  const tx=ox+D.pts[0][0]*nx*cs,ty=oy+D.pts[0][1]*ny*cs;s+=`<text x="${tx+8}" y="${ty+4}" opacity="${q}" style="font-weight:700;paint-order:stroke;stroke:${css('--bg')};stroke-width:3px">Tumaco</text>`;
  s+=`<g data-e="1" opacity="${q}">${star(ox+D.epi[0]*nx*cs,oy+D.epi[1]*ny*cs,8,'#c4261d')}</g>`;
  ms.innerHTML=s+`<text x="${W-4}" y="12" text-anchor="end" style="font-weight:700">N↑</text>`;}
const playMap=anim(mapEl,drawMap,1600);
const LEG={mx:`<div class="rp"></div>0 → 4 m o más (escala de raíz). Beige: tierra. <span style="color:#c4261d">★</span> epicentro; ● estaciones.`,
 ar:`<div class="rpx" style="background:linear-gradient(90deg,${ARR.join(',')})"></div>Primer arribo: 0 → 110 min (oscuro, antes).`,
 e0:`<div class="rpx" style="background:linear-gradient(90deg,${DIV.join(',')})"></div>Deformación inicial del fondo, η₀: −1,3 → +3,1 m.`};
const leg=$('crcd-leg');leg.innerHTML=LEG.mx;
R.querySelectorAll('.sg button').forEach(b=>b.addEventListener('click',()=>{layer=b.dataset.l;R.querySelectorAll('.sg button').forEach(x=>x.setAttribute('aria-pressed',x===b));leg.innerHTML=LEG[layer];playMap();}));
const ST=['Celda de mar de 10,7 m a 4,7 km. η máx. 3,7 m; run-up 1979: 0,8 m (Herd) o 3 m (NOAA)','η máx. 1,5 m; run-up 1979: 2,5 m (Herd) o 6 m (NOAA)','Mareógrafo: primera ola a los 99 min; el modelo no da ola mayor de 0,1 m','Retroceso observado a los 5–6 min; el modelo ya baja en t = 0','η máx. 0,4 m; run-up NOAA 5 m','Comparten celda. η máx. 0,4 m; run-up NOAA 2 y 3 m'];
mapEl.addEventListener('mousemove',e=>{if(!geo)return;const t=e.target,r=mapEl.getBoundingClientRect();
  const g=t.closest&&t.closest('g[data-s]');if(g){const k=+g.dataset.s;return showTip(e,`<b>${esc(D.pts[k][2])}</b><br>${ST[k]}`);}
  if(t.closest&&t.closest('g[data-e]'))return showTip(e,'<b>Epicentro</b> (NEIS, en Herd et al., 1981)<br>1,584° N, 79,386° O; unos 80 km al suroeste de Tumaco');
  const i=Math.floor((e.clientX-r.left-geo.ox)/geo.cs),j=Math.floor((e.clientY-r.top-geo.oy)/geo.cs);
  if(!(i>=0&&j>=0&&i<nx&&j<ny))return hideTip();const m=D.mx[j][i],a=D.ar[j][i],z=D.e0[j][i];
  if(m==null&&D.land[j][i])return showTip(e,`Tierra${Math.abs(z)>=.05?`<br>η₀ ${fmt(z,1)} m`:''}`);
  if(m==null)return hideTip();
  showTip(e,`η máx. <b>${fmt(m,1)} m</b>${a!=null?` · arribo <b>${fmt(a)} min</b>`:''}<br>η₀ ${fmt(z,1)} m`);});
mapEl.addEventListener('mouseleave',hideTip);

/* KPIs y flujo */
const SRC=['DEM NOAA/NCEI','Mw 8,3 (literatura)','Herd et al. (1981)','NOAA/NGDC'],PH=['F1 Dominio','F2 Fuente Okada','F3 Propagación','F4 Arribo','F5 Observaciones'],RES='Sensib.';
const E1=[[0,0],[1,1],[0,2],[2,4],[3,4]],E2=[1,2,3],E3=[];
"""

KP = "const KP=[[452,'muertes en Nariño en 1979'],[8.3,'magnitud del sismo (Mw)',1],[110,'minutos simulados'],[7,'estaciones comparables de 12']];"

T = r"""
const T=[
 {l:'Fase 1 · Datos y dominio',b:'450 m',t:'de resolución: 1 065 × 1 084 celdas sobre unos 479 × 488 km.',n:'DEM de NOAA/NCEI (15″) reproyectado a UTM 17N.'},
 {l:'Fase 2 · Fuente de Okada',b:'7,4 m',t:'de deslizamiento con Mw 8,3; el fondo sube hasta 3,1 m y baja hasta 1,3 m.',n:'Geometría supuesta: 200 × 80 km, rumbo 30°, buzamiento 15°.'},
 {l:'Fase 3 · Propagación',b:'99,96 %',t:'de la amplitud conservada por la malla escalonada en la prueba de onda plana.',n:'Aguas someras no lineales; Manning n = 0,025, sin calibrar; Δt = 1 s.'},
 {l:'Fase 4 · Arribo a Tumaco',b:'22 min',t:'primer ascenso; cresta de 3,7 m a los 28 min y descenso hasta −3,3 m.',n:'Celda de mar de 10,7 m de profundidad, a 4,7 km de la coordenada.'},
 {l:'Fase 5 · Observaciones de 1979',b:'0,8–3 m',t:'de run-up en Tumaco según la fuente: no hay validación.',n:'η en el mar no equivale a run-up; las fuentes no se promedian.',pa:'Parcial'},
 {l:'Fase 6 · Sensibilidad',b:'19–25 min',t:'de arribo en todos los casos; la amplitud va de 2,3 a 4,6 m.',n:'Ecuaciones lineales, malla de 900 m, un parámetro a la vez.'}];
const RPB='<li>Los tres cuadernos corren en CPU, sin GPU ni TPU (unos 13 min en un Apple M1).</li><li>El DEM recortado y las observaciones de 1979 están en <code>data/</code>.</li><li>Las dos fuentes de run-up no se promedian: se trabaja con el rango.</li>';
const REPO='https://github.com/scr-ungrd/cuadernos-reproducibles-crc002';
"""


DR_JS = r"""
const fx=(f,n,l=0,r=0)=>k=>l+k/(n-1)*(f.clientWidth-l-r);
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,P=D.prof,n=P.length,top=18,bot=H-14,lo=-4500,hi=1500,X=fx(f,n),Y=v=>top+(hi-Math.max(lo,Math.min(hi,v)))/(hi-lo)*(bot-top),m=Math.max(2,Math.round(ease(p)*n));
   let g=`M${X(0)} ${bot}`;for(let k=0;k<m;k++)g+=`L${X(k).toFixed(1)} ${Y(P[k]).toFixed(1)}`;g+=`L${X(m-1)} ${bot}Z`;
   let s=ttl('Perfil oeste–este por Tumaco (m)')+`<rect x="0" y="${Y(0)}" width="${X(m-1)}" height="${bot-Y(0)}" fill="#0279b0" opacity=".28"/><path d="${g}" fill="${css('--land')}" stroke="${css('--muted')}" stroke-width=".8"/>`;
   const tk=100;if(m>tk)s+=`<line x1="${X(tk)}" x2="${X(tk)}" y1="${top}" y2="${bot}" stroke="#9e1f1a" stroke-dasharray="3 3"/><text x="${X(tk)-4}" y="${top+10}" text-anchor="end" style="font-weight:700;fill:#9e1f1a">Tumaco</text>`;
   s+=`<text class="ax" x="0" y="${H-2}">0 km</text><text class="ax" x="${W}" y="${H-2}" text-anchor="end">479 km</text><text class="ax" x="${W}" y="${Y(0)-3}" text-anchor="end">0 m</text><text class="ax" x="${W}" y="${Y(-4000)+4}" text-anchor="end">−4 000</text>`;
   for(let k=0;k<n;k+=8)s+=`<g data-t="${fmt(k*D.dxp)} km: ${P[k]>=0?'tierra a '+fmt(P[k]):'mar de '+fmt(-P[k])} m"><rect x="${X(k)}" y="${top}" width="${X(8)-X(0)}" height="${bot-top}" fill="transparent"/></g>`;
   return s;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,P=D.pe,n=P.length,top=18,bot=H-14,lo=-1.6,hi=3.5,X=fx(f,n),Y=v=>top+(hi-v)/(hi-lo)*(bot-top),q=ease(p);
   const ar=sg=>{let d=`M${X(0)} ${Y(0)}`;P.forEach((v,k)=>{const w=sg>0?Math.max(v,0):Math.min(v,0);d+=`L${X(k).toFixed(1)} ${Y(w*q).toFixed(1)}`;});return d+`L${X(n-1)} ${Y(0)}Z`;};
   const kM=P.indexOf(Math.max(...P)),km=P.indexOf(Math.min(...P));
   let s=ttl('η₀ inicial, perfil oeste–este a 1,93° N (m)')+`<line x1="0" x2="${W}" y1="${Y(0)}" y2="${Y(0)}" stroke="${css('--line')}"/><path d="${ar(1)}" fill="#d8572a" opacity=".85"/><path d="${ar(-1)}" fill="#0279b0" opacity=".85"/>`;
   if(q>.95)s+=`<text x="${X(kM)+6}" y="${Y(P[kM])+8}" style="font-weight:700;fill:#9e1f1a">+${fmt(P[kM],1)} m</text><text x="${X(km)+6}" y="${Y(P[km])+2}" style="font-weight:700;fill:#0279b0">${fmt(P[km],1)} m</text>`;
   for(let k=0;k<n;k+=6)s+=`<g data-t="${fmt(k*D.dxp)} km del borde oeste: η₀ = ${fmt(P[k],2)} m"><rect x="${X(k)}" y="${top}" width="${X(6)-X(0)}" height="${bot-top}" fill="transparent"/></g>`;
   return s+`<text class="ax" x="0" y="${H-2}">oeste</text><text class="ax" x="${W}" y="${H-2}" text-anchor="end">este (costa)</text>`;},
 p=>ttl('Amplitud conservada tras 119 km (%)')+bars(figs[2].querySelector('svg'),[['v1 · Lax-Friedrichs',43,'#8a93a6','Versión 1, malla colocada: conserva el 43 %','43 %'],['v2–v3 · malla escalonada',99.96,'#0279b0','Arakawa C, forward-backward: conserva el 99,96 %','99,96 %']],100,p,{top:26}),
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,P=D.ser,n=P.length,top=18,bot=H-14,lo=-3.6,hi=4.3,X=k=>k/(n-1)*W,Y=v=>top+(hi-v)/(hi-lo)*(bot-top),m=Math.max(2,Math.round(ease(p)*n)),tm=v=>v*3;
   let d='';for(let k=0;k<m;k++)d+=(k?'L':'M')+X(k).toFixed(1)+' '+Y(P[k]).toFixed(1);
   let s=ttl('η en la celda de Tumaco (m), 0–110 min')+`<line x1="0" x2="${W}" y1="${Y(0)}" y2="${Y(0)}" stroke="${css('--line')}"/><path d="${d}" fill="none" stroke="#0279b0" stroke-width="1.6"/>`;
   if(m>tm(21.85))s+=`<line x1="${X(tm(21.85))}" x2="${X(tm(21.85))}" y1="${top}" y2="${bot}" stroke="#d8572a" stroke-dasharray="3 3"/><text x="${X(tm(21.85))-3}" y="${bot-3}" text-anchor="end" style="font-weight:700;fill:#d8572a">22 min</text>`;
   if(m>tm(27.9))s+=`<circle cx="${X(tm(27.9))}" cy="${Y(3.71)}" r="4" fill="#9e1f1a"/><text x="${X(tm(27.9))+7}" y="${Y(3.71)+4}" style="font-weight:700;fill:#9e1f1a">3,7 m a los 28 min</text>`;
   for(let k=0;k<n;k+=15)s+=`<g data-t="t = ${fmt(k/3)} min: η = ${fmt(P[k],2)} m"><rect x="${X(k)}" y="${top}" width="${X(15)}" height="${bot-top}" fill="transparent"/></g>`;
   return s+`<text class="ax" x="0" y="${H-2}">0</text><text class="ax" x="${W}" y="${H-2}" text-anchor="end">110 min</text>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,top=24,bot=H-16,max=6.5,S=[['Tumaco',.8,3,3.7],['S. Juan',2.5,6,1.5],['Gorgona',null,5,.4],['Guapi',null,2,.4],['V. Larga',null,3,.4]],
   C=[['Herd','#8a93a6'],['NOAA','#f39a4c'],['Simulado','#0279b0']],gw=W/S.length,bw=Math.min(16,(gw-10)/3);
   let s=`<text x="0" y="10" style="font-size:11px;font-weight:700"><tspan style="fill:#8a93a6">■ Herd</tspan>  <tspan style="fill:#f39a4c">■ NOAA/NGDC</tspan>  <tspan style="fill:#0279b0">■ η máx. simulada</tspan> (m)</text><line x1="0" x2="${W}" y1="${bot}" y2="${bot}" stroke="${css('--line')}"/>`;
   S.forEach(([nm,...v],k)=>{const x0=k*gw+(gw-bw*3-4)/2;v.forEach((y,c)=>{if(y==null)return;const q=ease(p*1.6-k*.1-c*.08),h=y/max*(bot-top)*q,x=x0+c*(bw+2);
     s+=`<g data-t="${nm} · ${C[c][0]}: ${fmt(y,1)} m"><rect x="${x}" y="${top}" width="${bw}" height="${bot-top}" fill="transparent"/><rect x="${x}" y="${bot-h}" width="${bw}" height="${h}" rx="2" fill="${C[c][1]}"/></g>`;});
     s+=`<text class="ax" x="${k*gw+gw/2}" y="${H-3}" text-anchor="middle" style="font-size:10px">${nm}</text>`;});
   return s;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,top=18,lw=76,lo=2,hi=5,X=v=>lw+(v-lo)/(hi-lo)*(W-lw-8),
   Rw=[['Mw 8,2',3.22,3.22,'22,0'],['Buzamiento',4.41,4.61,'21,3–22,3'],['Rumbo',3.86,3.90,'18,9–23,4'],['Longitud',3.83,4.22,'22,2'],['Prof. borde',4.40,4.49,'21,7–22,0'],['Parám. v1',2.31,2.31,'24,7']],
   rh=(H-top-14)/Rw.length;let s=ttl('η máx. en Tumaco (m); línea: caso base, 4,55 m')+`<line x1="${X(4.55)}" x2="${X(4.55)}" y1="${top}" y2="${H-14}" stroke="#9e1f1a" stroke-dasharray="3 3"/>`;
   Rw.forEach(([nm,a,b,t],k)=>{const y=top+rh*(k+.5),q=ease(p*1.6-k*.1),xa=X(4.55+(a-4.55)*q),xb=X(4.55+(b-4.55)*q);
     s+=`<g data-t="${nm}: ${a===b?fmt(a,2):fmt(a,2)+'–'+fmt(b,2)} m; arribo ${t} min"><rect x="0" y="${y-rh/2}" width="${W}" height="${rh}" fill="transparent"/><text x="0" y="${y+4}" style="font-size:10.5px">${nm}</text><line x1="${xa}" x2="${xb}" y1="${y}" y2="${y}" stroke="#d8572a" stroke-width="5" stroke-linecap="round"/><circle cx="${xa}" cy="${y}" r="3" fill="#d8572a"/><circle cx="${xb}" cy="${y}" r="3" fill="#d8572a"/></g>`;});
   return s+`<text class="ax" x="${X(2)}" y="${H-2}">2 m</text><text class="ax" x="${X(5)}" y="${H-2}" text-anchor="end">5 m</text>`;}];
"""

CMD = r"""const CMD=[['c','# en una terminal (macOS, Linux o Git Bash en Windows)'],['','git clone https://github.com/scr-ungrd/cuadernos-reproducibles-crc002.git'],['','cd cuadernos-reproducibles-crc002'],['c','# entorno'],['','conda env create -f environment.yml'],['','conda activate tsunami-tumaco'],['c','# los tres cuadernos, en orden (unos 13 min)'],['','cd notebooks'],['','for nb in 01-bathymetry 02-simulation 03-visualization; do'],['','  jupyter nbconvert --execute --inplace --to notebook $nb.ipynb'],['','done; cd ..'],['c','# sitio y PDF'],['','myst build --html && myst build --typst'],['ok','✓ listo: sitio y article.pdf']];"""
