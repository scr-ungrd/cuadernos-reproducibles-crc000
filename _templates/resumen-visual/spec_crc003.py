PAGE = dict(
    code='CRC003',
    badge='CRC003 · Resumen visual',
    h4='Más sismos registrados no es más actividad: con magnitud 4,5 o más, la tasa se mantiene en unos 94 al año',
    map_block="""<div class="tl" data-i="m"><div class="mp"><div class="fg" id="crcd-map"><canvas></canvas><svg></svg></div>
    <div><div class="lb">Epicentros, 2000–2026</div><div class="tx">Catálogo del USGS con M ≥ 3,0, en celdas de unos 39 km. Pasa el cursor por el mapa.</div>
    <div class="sg" role="group" aria-label="Capa del mapa"><button data-l="cn" aria-pressed="true">Sismos</button><button data-l="pm" aria-pressed="false">Profundidad</button><button data-l="big" aria-pressed="false">M ≥ 7</button></div>
    <div class="nt" id="crcd-leg"></div><div class="nt" style="margin-top:6px"><span class="tg" style="margin:0">La caja incluye países vecinos</span> Contornos: Natural Earth; Colombia en trazo grueso.</div></div></div></div>""",
    flow_text='Dos descargas del USGS, una de NOAA/NCEI y los límites de geoBoundaries; la ficha de Córdoba reúne el catálogo ampliado y la completitud.',
    doi='10.5281/zenodo.24322597',
)

KP = "const KP=[[4769,'sismos de M ≥ 3,0, 2000–2026'],[11085,'sismos del USGS en el catálogo ampliado, 1900–2026'],[2042,'sismos por encima de Mc = 4,5'],[94,'sismos de M ≥ 4,5 al año desde 1973',0,'≈']];"

MAP_JS = r"""
/* Mapa: caja de 5° S a 13° N y de 82° O a 65° O, en 51 × 48 celdas; norte arriba */
const G=D.cn,ny=G.length,nx=G[0].length,BX=[-82,-5,-65,13];
const DEP=['#e3f1f9','#9fd0e8','#4fa6cf','#0279b0','#0a2f5c'];
const mapEl=$('crcd-map'),cv=mapEl.querySelector('canvas'),ms=mapEl.querySelector('svg');let layer='cn',geo=null;
function drawMap(p){const W=mapEl.clientWidth,H=mapEl.clientHeight,dpr=devicePixelRatio||1,cs=Math.min(W/nx,H/ny),ox=(W-cs*nx)/2,oy=(H-cs*ny)/2;geo={cs,ox,oy};
  cv.width=W*dpr;cv.height=H*dpr;const c=cv.getContext('2d');c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,W,H);const xs=ease(p)*nx,ln=css('--line');
  c.fillStyle=css('--panel');c.fillRect(ox,oy,nx*cs,ny*cs);
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const n=G[j][i];if(n==null)continue;
    c.fillStyle=i>=xs&&layer!=='big'?ln:(layer==='pm'?ramp(DEP,Math.min(D.pm[j][i],200)/200):ramp(HEAT,Math.log10(n)/Math.log10(300)));
    c.globalAlpha=layer==='big'?.35:1;c.fillRect(ox+i*cs,oy+j*cs,cs+.5,cs+.5);c.globalAlpha=1;}
  if(layer!=='big'&&p<1){c.fillStyle='#0279b0';c.fillRect(ox+xs*cs-1,oy,2.5,ny*cs);}
  const PX=q=>ox+q*nx*cs,PY=q=>oy+q*ny*cs;
  let s=D.ln.map(([col,pts])=>`<path d="M${pts.map(q=>PX(q[0]).toFixed(1)+' '+PY(q[1]).toFixed(1)).join('L')}Z" fill="none" stroke="${col?css('--navy'):css('--muted')}" stroke-width="${col?1.6:.7}" opacity="${col?.9:.6}"/>`).join('');
  if(layer==='big')s+=D.big.map((b,k)=>`<g data-b="${k}" opacity="${ease(p*2-k/D.big.length)}"><circle cx="${PX(b[0])}" cy="${PY(b[1])}" r="${3+(b[2]-7)*9}" fill="#9e1f1a" fill-opacity=".55" stroke="#fff" stroke-width="1.2"/></g>`).join('');
  ms.innerHTML=s+`<text x="${W-4}" y="12" text-anchor="end" style="font-weight:700">N↑</text>`;}
const playMap=anim(mapEl,drawMap,1600);
const LEG={cn:'<div class="rp"></div>1 → 300 o más sismos por celda (escala logarítmica).',
 pm:`<div class="rpx" style="background:linear-gradient(90deg,${DEP.join(',')})"></div>Profundidad mediana: 0 → 200 km o más.`,
 big:'<span style="color:#9e1f1a;font-weight:700">●</span> Los diez sismos de M ≥ 7; varios ocurrieron fuera de Colombia.'};
const leg=$('crcd-leg');leg.innerHTML=LEG.cn;
R.querySelectorAll('.sg button').forEach(b=>b.addEventListener('click',()=>{layer=b.dataset.l;R.querySelectorAll('.sg button').forEach(x=>x.setAttribute('aria-pressed',x===b));leg.innerHTML=LEG[layer];playMap();}));
mapEl.addEventListener('mousemove',e=>{if(!geo)return;const t=e.target,r=mapEl.getBoundingClientRect();
  const g=t.closest&&t.closest('g[data-b]');if(g){const b=D.big[+g.dataset.b];return showTip(e,`<b>M ${fmt(b[2],1)}</b> · ${b[3]}<br>${esc(b[4])}<br>${fmt(b[5])} km de profundidad`);}
  const i=Math.floor((e.clientX-r.left-geo.ox)/geo.cs),j=Math.floor((e.clientY-r.top-geo.oy)/geo.cs);
  if(!(i>=0&&j>=0&&i<nx&&j<ny)||G[j][i]==null)return hideTip();
  const la=BX[3]-(j+.5)*(BX[3]-BX[1])/ny,lo=BX[0]+(i+.5)*(BX[2]-BX[0])/nx;
  showTip(e,`<b>${fmt(G[j][i])} sismo${G[j][i]>1?'s':''}</b> de M ≥ 3,0<br>profundidad mediana ${fmt(D.pm[j][i])} km<br><span style="opacity:.75">${fmt(Math.abs(la),1)}° ${la<0?'S':'N'}, ${fmt(-lo,1)}° O</span>`);});
mapEl.addEventListener('mouseleave',hideTip);

const SRC=['USGS 2000–2026','USGS 1900–2026','NOAA/NCEI','geoBoundaries'],PH=['F1 Catálogo','F2 Gutenberg-R.','F3 Profundidad','F4 Completitud','F5 Cortes'],RES='Córdoba';
const E1=[[0,0],[0,1],[0,2],[1,3],[2,3],[1,4]],E2=[3],E3=[1,3];
"""

T = r"""
const T=[
 {l:'Fase 1 · Catálogo USGS',b:'4 769',t:'sismos de M ≥ 3,0 entre 2000 y noviembre de 2026; 385 en 2026.',n:'Servicio FDSN del USGS, corte del 2026-11-16; 2026 es un año parcial.'},
 {l:'Fase 2 · Gutenberg-Richter',b:'b = 1,22',t:'± 0,03 con Mc = 4,5 y 2 042 sismos; la regresión da 0,86.',n:'Máxima verosimilitud de Aki-Utsu; magnitudes de tipos mezclados.'},
 {l:'Fase 3 · Profundidad focal',b:'56,5 %',t:'de los sismos son superficiales (hasta 70 km); 43,5 % son intermedios.',n:'Un solo sismo profundo (más de 300 km) en el catálogo base.'},
 {l:'Fase 4 · Completitud en el tiempo',b:'96,8 %',t:'del catálogo ampliado es posterior a 1973: el aumento es instrumental.',n:'Con M ≥ 4,5, unos 94 sismos al año desde 1973, casi sin tendencia.'},
 {l:'Fase 5 · Cortes transversales',b:'2',t:'segmentos de sismicidad intermedia que se hunden hacia el este.',n:'Franjas de latitud; los 700 mayores sismos de cada una, hasta 200 km.'},
 {l:'Fase 6 · Ficha de Córdoba',b:'505',t:'sismos a menos de 100 km; uno de M ≥ 5 cada 9 meses y uno de M ≥ 6 cada 11 años.',n:'b = 1,16 ± 0,07 desde 1973. Frecuencia en el entorno, no amenaza.',pa:'Piloto'}];
const RPB='<li>El cuaderno descarga los catálogos del USGS al ejecutarse, sin registro ni clave, con fecha de corte fija.</li><li>Una copia de las descargas queda en <code>data/</code>, con sus sumas de verificación.</li><li>Para un estudio de amenaza se debe usar el catálogo del Servicio Geológico Colombiano.</li>';
const REPO='https://github.com/scr-ungrd/cuadernos-reproducibles-crc003';
"""

DR_JS = r"""
const DR=[
 p=>{const A=D.anual;return ttl('Sismos por año (M ≥ 3,0)')+`<text x="${figs[0].clientWidth}" y="10" text-anchor="end" style="font-size:10.5px;fill:#f39a4c;font-weight:700">2026 parcial</text>`+
   bars(figs[0].querySelector('svg'),A.map((v,k)=>[(2000+k)%10===5?2000+k:'',v,k===26?'#f39a4c':'#0279b0',`${2000+k}: ${fmt(v)} sismos${k===26?' (año parcial)':''}`]),Math.max(...A)*1.08,p,{top:18});},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,g=D.gr,top=18,bot=H-14,l=22,X=m=>l+(m-4.4)/(7.9-4.4)*(W-l-4),Y=v=>top+(3.5-v)/3.5*(bot-top),n=g.m.length,q=ease(p);
   const y0=Math.log10(g.n[0]),ml=m=>y0-g.b*(m-g.m[0]),rl=m=>g.a-g.bls*m;
   let s=ttl('log₁₀ N acumulado sobre Mc')+`<text x="${W}" y="10" text-anchor="end" style="font-size:10.5px;font-weight:700"><tspan style="fill:#9e1f1a">— b 1,22 MV</tspan>  <tspan style="fill:#8a93a6">··· 0,86 regresión</tspan></text>`;
   s+=`<line x1="${l}" x2="${W}" y1="${bot}" y2="${bot}" stroke="${css('--line')}"/>`;[0,1,2,3].forEach(v=>s+=`<text class="ax" x="0" y="${Y(v)+4}">${v}</text>`);
   const xe=4.45+(7.85-4.45)*q;s+=`<line x1="${X(4.45)}" y1="${Y(ml(4.45))}" x2="${X(xe)}" y2="${Y(Math.max(0,ml(xe)))}" stroke="#9e1f1a" stroke-width="1.8"/><line x1="${X(4.45)}" y1="${Y(rl(4.45))}" x2="${X(xe)}" y2="${Y(Math.max(0,rl(xe)))}" stroke="#8a93a6" stroke-width="1.5" stroke-dasharray="2 3"/>`;
   g.m.forEach((m,k)=>{if(k/n>q)return;s+=`<g data-t="M ≥ ${fmt(m-.05,1)}: ${fmt(g.n[k])} sismos"><circle cx="${X(m)}" cy="${Y(Math.log10(g.n[k]))}" r="7" fill="transparent"/><circle cx="${X(m)}" cy="${Y(Math.log10(g.n[k]))}" r="2.6" fill="#0279b0"/></g>`;});
   return s+`<text class="ax" x="${X(4.5)}" y="${H-2}" text-anchor="middle">4,5</text><text class="ax" x="${X(6)}" y="${H-2}" text-anchor="middle">6</text><text class="ax" x="${X(7.5)}" y="${H-2}" text-anchor="middle">7,5</text>`;},
 p=>{const h=D.hist;return ttl('Sismos por profundidad focal (intervalos de 20 km)')+bars(figs[2].querySelector('svg'),h.map((v,k)=>{const a=k*20;return[a%100?'':a,v,a<70?'#f39a4c':(a<300?'#d8572a':'#9e1f1a'),`${a}–${a+20} km: ${fmt(v)} sismos (${a<70?'superficial':(a<300?'intermedia':'profunda')})`];}),Math.max(...h)*1.08,p,{top:18})+
   `<text x="${figs[2].clientWidth}" y="26" text-anchor="end" style="font-size:10.5px;font-weight:700"><tspan style="fill:#f39a4c">■ ≤ 70 km</tspan> <tspan style="fill:#d8572a">■ 70–300</tspan></text>`;},
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,top=24,bot=H-14,yr=D.y73,n=yr.length,mx=480,Y=v=>bot-v/mx*(bot-top),bw=W/n,q=ease(p);
   let s=ttl('Sismos por año desde 1973')+`<text x="${W}" y="10" text-anchor="end" style="font-size:10.5px;font-weight:700"><tspan style="fill:#f39a4c">■ todos (M ≥ 2,5)</tspan>  <tspan style="fill:#9e1f1a">— M ≥ 4,5</tspan></text>`,d='';
   yr.forEach((y,k)=>{const qk=ease(p*1.6-k/n*.6),t=D.todos[k],m=D.m45[k];s+=`<g data-t="${y}: ${fmt(t)} sismos; ${fmt(m)} con M ≥ 4,5${k===n-1?' (año parcial)':''}"><rect x="${k*bw}" y="${top}" width="${bw}" height="${bot-top}" fill="transparent"/><rect x="${k*bw+.5}" y="${bot-(bot-Y(t))*qk}" width="${Math.max(1,bw-1)}" height="${(bot-Y(t))*qk}" fill="${k===n-1?'#fff1d6':'#fcc88a'}"/></g>`;
     if(k/n<=q)d+=(d?'L':'M')+(k*bw+bw/2).toFixed(1)+' '+Y(m).toFixed(1);});
   s+=`<path d="${d}" fill="none" stroke="#9e1f1a" stroke-width="1.8" pointer-events="none"/>`;
   if(q>.95)s+=`<line x1="0" x2="${W}" y1="${Y(93.8)}" y2="${Y(93.8)}" stroke="#9e1f1a" stroke-dasharray="3 3" pointer-events="none"/><text x="2" y="${Y(93.8)+12}" style="font-weight:700;fill:#9e1f1a;font-size:10.5px">media 94</text>`;
   return s+`<line x1="0" x2="${W}" y1="${bot}" y2="${bot}" stroke="${css('--line')}"/><text class="ax" x="0" y="${H-2}">1973</text><text class="ax" x="${W}" y="${H-2}" text-anchor="end">2026 (parcial)</text>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,top=18,bot=H-14,X=lo=>(lo+79.5)/8.5*W,Y=z=>top+z/200*(bot-top),C={buc:['#d8572a','Bucaramanga (6,3–7,3° N)'],occ:['#0279b0','Chocó–Eje Cafetero (4,3–5,7° N)']};
   let s=`<text x="0" y="10" style="font-size:10.5px;font-weight:700"><tspan style="fill:#0279b0">● Chocó–Eje Cafetero</tspan>  <tspan style="fill:#d8572a">● nido de Bucaramanga</tspan></text>`;
   ['occ','buc'].forEach((k,ki)=>D.cs[k].forEach((e,i)=>{const o=ease(p*1.8-ki*.4-i/D.cs[k].length*.4);if(o<=0)return;
     s+=`<g data-t="${C[k][1]}: M ${fmt(e[2],1)}, ${fmt(e[1])} km, ${fmt(-e[0],2)}° O"><circle cx="${X(e[0]).toFixed(1)}" cy="${Y(e[1]).toFixed(1)}" r="${(.8+(e[2]-2.5)*.55).toFixed(1)}" fill="${C[k][0]}" fill-opacity="${(.55*o).toFixed(2)}"/></g>`;}));
   return s+`<line x1="0" x2="${W}" y1="${top}" y2="${top}" stroke="${css('--line')}"/><text class="ax" x="${W}" y="${bot}" text-anchor="end">200 km</text><text class="ax" x="0" y="${H-2}">79,5° O</text><text class="ax" x="${W}" y="${H-2}" text-anchor="end">71° O → este</text>`;},
 p=>ttl('Sismos de M ≥ 2,5 desde 1900, según la distancia')+bars(figs[5].querySelector('svg'),[['Dentro del depto.',38,'#9e1f1a','38 sismos dentro de Córdoba','38'],['A menos de 50 km',226,'#d8572a','226 sismos a menos de 50 km del límite','226'],['A menos de 100 km',505,'#f39a4c','505 sismos a menos de 100 km del límite','505']],560,p,{top:26})];
"""

CMD = r"""const CMD=[['c','# en una terminal (macOS, Linux o Git Bash en Windows)'],['','git clone https://github.com/scr-ungrd/cuadernos-reproducibles-crc003.git'],['','cd cuadernos-reproducibles-crc003'],['c','# entorno'],['','conda env create -f environment.yml'],['','conda activate riesgos-sismicidad'],['c','# repetir las descargas (opcional)'],['','python scripts/descargar_catalogo.py 2026-11-16'],['','python scripts/descargar_noaa.py'],['c','# pruebas, cuaderno y pruebas de resultados'],['','python scripts/probar_datos.py'],['','jupyter nbconvert --execute --inplace --to notebook \\'],['cn','    sismicidad-colombia.ipynb'],['','python scripts/probar_resultados.py'],['c','# sitio y PDF'],['','myst build --html && myst build --typst'],['ok','✓ listo: sitio y article.pdf']];"""
