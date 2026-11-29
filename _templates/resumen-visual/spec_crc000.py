PAGE = dict(
    code='CRC000',
    badge='CRC000 · Resumen visual',
    h4='El Pacífico pasó de condiciones frías a finales de 2025 a un El Niño de +2,46 °C en 2026',
    map_block="""<div class="tl" data-i="m"><div class="mp"><div class="fg" id="crcd-map"><canvas></canvas><svg></svg></div>
    <div><div class="lb">El ONI, temporada por temporada</div><div class="tx">Cada columna es un año (1950–2026) y cada fila una temporada móvil de tres meses. Pasa el cursor por la matriz.</div>
    <div class="sg" role="group" aria-label="Capa de la matriz"><button data-l="an" aria-pressed="true">Anomalía</button><button data-l="fa" aria-pressed="false">Fase</button><button data-l="ep" aria-pressed="false">Episodios</button></div>
    <div class="nt" id="crcd-leg"></div></div></div></div>""",
    flow_text='Una fuente y dos criterios de la NOAA: el umbral clasifica cada temporada y la persistencia define los episodios.',
    doi='',
    warn='Plantilla de la serie: el ejemplo del ONI muestra la estructura, no es un análisis de riesgo.',
    link='<a href="https://github.com/scr-ungrd/cuadernos-reproducibles-crc000">Repositorio de la plantilla</a>',
)

KP = "const KP=[[921,'temporadas del ONI desde 1950'],[235,'temporadas de El Niño (≥ +0,5 °C)'],[238,'temporadas de La Niña (≤ −0,5 °C)'],[5,'temporadas seguidas para declarar un episodio']];"

MAP_JS = r"""
/* Matriz año × temporada; colores de fase de la serie */
const SE=['DJF','JFM','FMA','MAM','AMJ','MJJ','JJA','JAS','ASO','SON','OND','NDJ'],FN={N:'El Niño',L:'La Niña','0':'Neutral'},FC={N:'#d8572a',L:'#0279b0','0':'#8a93a6'};
const DIV=['#0a2f5c','#0279b0','#e9eef5','#f39a4c','#9e1f1a'],dv=v=>ramp(DIV,.5+Math.max(-2.6,Math.min(2.6,v))/5.2);
const M=D.M,nx=M.length,ny=12;
const mapEl=$('crcd-map'),cv=mapEl.querySelector('canvas'),ms=mapEl.querySelector('svg');let layer='an',geo=null;
function drawMap(p){const W=mapEl.clientWidth,H=mapEl.clientHeight,dpr=devicePixelRatio||1,l=26,b=14,t=4,cw=(W-l)/nx,ch=(H-b-t)/ny;geo={l,t,cw,ch};
  cv.width=W*dpr;cv.height=H*dpr;const c=cv.getContext('2d');c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,W,H);const xs=ease(p)*nx,ln=css('--line');
  for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const e=M[i][j];if(!e)continue;
    let k=layer==='an'?dv(e[0]):(layer==='fa'?FC[e[1]]:(e[2]?FC[e[1]]:ln));if(i>=xs)k=ln;
    c.fillStyle=k;c.fillRect(l+i*cw,t+j*ch,cw+.4,ch+.4);}
  if(p<1){c.fillStyle='#0279b0';c.fillRect(l+xs*cw-1,t,2.5,ny*ch);}
  let s=['DJF','JJA','NDJ'].map(q=>{const j=SE.indexOf(q);return `<text class="ax" x="0" y="${t+(j+.5)*ch+4}" style="font-size:9.5px">${q}</text>`;}).join('');
  [1950,1975,2000,2026].forEach(y=>{const x=l+(y-D.y0+.5)*cw;s+=`<text class="ax" x="${x}" y="${H-2}" text-anchor="${y===1950?'start':(y===2026?'end':'middle')}" style="font-size:10px">${y}</text>`;});
  ms.innerHTML=s;}
const playMap=anim(mapEl,drawMap,1600);
const LEG={an:`<div class="rpx" style="background:linear-gradient(90deg,${DIV.join(',')})"></div>Anomalía: −2,6 → +2,6 °C (Niño 3.4).`,
 fa:`<span style="color:${FC.N};font-weight:700">■</span> El Niño (≥ +0,5 °C) <span style="color:${FC.L};font-weight:700">■</span> La Niña (≤ −0,5 °C) <span style="color:${FC['0']};font-weight:700">■</span> Neutral.`,
 ep:'Solo las temporadas que hacen parte de un episodio de 5 temporadas o más; el resto en gris claro.'};
const leg=$('crcd-leg');leg.innerHTML=LEG.an;
R.querySelectorAll('.sg button').forEach(b=>b.addEventListener('click',()=>{layer=b.dataset.l;R.querySelectorAll('.sg button').forEach(x=>x.setAttribute('aria-pressed',x===b));leg.innerHTML=LEG[layer];playMap();}));
mapEl.addEventListener('mousemove',e=>{if(!geo)return;const r=mapEl.getBoundingClientRect(),i=Math.floor((e.clientX-r.left-geo.l)/geo.cw),j=Math.floor((e.clientY-r.top-geo.t)/geo.ch);
  const v=i>=0&&j>=0&&i<nx&&j<ny?M[i][j]:null;if(!v)return hideTip();
  showTip(e,`<b>${SE[j]} ${D.y0+i}</b>: ${v[0]>0?'+':''}${fmt(v[0],2)} °C<br>${FN[v[1]]}${v[1]!=='0'?(v[2]?' · en episodio':' · sin episodio (racha de menos de 5)'):''}`);});
mapEl.addEventListener('mouseleave',hideTip);

const SRC=['ONI · NOAA CPC','Umbral ±0,5 °C','Persistencia: 5'],PH=['F1 Datos','F2 Índice temporal','F3 Umbral','F4 Persistencia','F5 Históricos'],RES='Recientes';
const E1=[[0,0],[0,1],[1,2],[2,3]],E2=[2,3,4],E3=[];
"""

T = r"""
const T=[
 {l:'Fase 1 · Datos',b:'921',t:'temporadas móviles del ONI desde DJF 1950, descargadas en cada ejecución.',n:'NOAA CPC; descarga del 2026-11-29. Las temporadas recientes pueden revisarse.'},
 {l:'Fase 2 · Índice temporal',b:'12',t:'temporadas móviles por año, cada una ubicada en su mes central.',n:'Las otras ocho siguen el mismo patrón; NDJ → diciembre.'},
 {l:'Fase 3 · Umbral',b:'±0,5 °C',t:'clasifica cada temporada: 235 de El Niño, 238 de La Niña y 448 neutrales.',n:'Umbral estándar de la NOAA sobre la anomalía en Niño 3.4.'},
 {l:'Fase 4 · Persistencia',b:'43',t:'episodios de 5 temporadas o más: 23 de El Niño y 20 de La Niña.',n:'Recalculado con la función marcar_episodios del cuaderno.'},
 {l:'Fase 5 · Episodios históricos',b:'+2,59 °C',t:'máximo de la serie, en NDJ 2015; La Niña 2010–2011 llegó a −1,57 °C.',n:'Episodios que destaca el cuaderno: 1997–1998, 2010–2011 y 2015–2016.'},
 {l:'Fase 6 · Temporadas recientes',b:'+2,46 °C',t:'en ASO 2026, tras −0,61 °C en OND 2025.',n:'Las 12 últimas temporadas de la serie; el episodio de 2026 sigue en curso.'}];
const RPB='<li>El cuaderno descarga el ONI de la NOAA en cada ejecución, sin registro ni clave.</li><li>Para resultados citables, fija la fecha de descarga y guarda una copia en <code>data/</code>.</li><li>Para usar la plantilla, reemplaza <code>notebooks/01_enos.ipynb</code> por tu análisis y conserva la estructura.</li>';
const REPO='https://github.com/scr-ungrd/cuadernos-reproducibles-crc000';
"""

DR_JS = r"""
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,top=18,bot=H-14,S=D.ser,n=S.length,bw=W/n,Y=v=>top+(2.7-v)/5.4*(bot-top),y0=Y(0),m=Math.round(ease(p)*n);
   let s=ttl('Anomalía del ONI (°C), 1950–2026');
   for(let k=0;k<m;k++){const v=S[k],y=Y(v);s+=`<rect x="${(k*bw).toFixed(2)}" y="${Math.min(y,y0).toFixed(1)}" width="${(bw+.3).toFixed(2)}" height="${Math.abs(y-y0).toFixed(1)}" fill="${FC[D.sf[k]]}"/>`;}
   for(let y=0;y<77;y++)s+=`<g data-t="${D.y0+y}: ${[0,1,2,3,4,5,6,7,8,9,10,11].map(j=>M[y][j]).filter(Boolean).map(v=>(v[0]>0?'+':'')+fmt(v[0],1)).join(' ')}"><rect x="${(y*12*bw).toFixed(1)}" y="${top}" width="${(12*bw).toFixed(1)}" height="${bot-top}" fill="transparent"/></g>`;
   return s+`<line x1="0" x2="${W}" y1="${Y(.5)}" y2="${Y(.5)}" stroke="${FC.N}" stroke-dasharray="3 3"/><line x1="0" x2="${W}" y1="${Y(-.5)}" y2="${Y(-.5)}" stroke="${FC.L}" stroke-dasharray="3 3"/><text class="ax" x="0" y="${H-2}">1950</text><text class="ax" x="${W}" y="${H-2}" text-anchor="end">2026</text>`;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,top=16,bot=H-14,lw=30,cw=(W-lw)/14,rh=(bot-top)/4,MS='DEFMAMJJASONDE';
   const MN=['diciembre','enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre','enero'];
   let s=ttl('Ejemplos: tres meses por temporada, ubicada en el central');
   for(let k=0;k<14;k++)s+=`<text class="ax" x="${lw+(k+.5)*cw}" y="${H-2}" text-anchor="middle" style="font-size:9.5px">${MS[k]}</text>`;
   [0,3,6,9].forEach((j,r)=>{const q=SE[j],o=ease(p*2-r/4),x0=lw+j*cw,y=top+(r+.5)*rh;
     s+=`<g data-t="${q}: ${MN[j]}–${MN[j+1]}–${MN[j+2]} → ${MN[j+1]}" opacity="${o}"><rect x="0" y="${y-rh/2}" width="${W}" height="${rh}" fill="transparent"/><text x="0" y="${y+4}" style="font-size:10.5px;font-weight:700">${q}</text><rect x="${x0+2}" y="${y-rh*.3}" width="${cw*3-4}" height="${rh*.6}" rx="2" fill="#9fd0e8"/><circle cx="${x0+cw*1.5}" cy="${y}" r="${Math.min(3,rh*.35)}" fill="#0a2f5c"/></g>`;});
   return s;},
 p=>ttl('Temporadas por fase')+bars(figs[2].querySelector('svg'),[['El Niño',D.cnt.N,FC.N,`El Niño: ${D.cnt.N} temporadas con anomalía ≥ +0,5 °C`,fmt(D.cnt.N)],['La Niña',D.cnt.L,FC.L,`La Niña: ${D.cnt.L} temporadas con anomalía ≤ −0,5 °C`,fmt(D.cnt.L)],['Neutral',D.cnt['0'],FC['0'],`Neutral: ${D.cnt['0']} temporadas entre −0,5 y +0,5 °C`,fmt(D.cnt['0'])]],500,p,{top:26}),
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,top=18,bot=H-12,E=D.eps,n=E.length,bw=W/n,mx=Math.max(...E.map(e=>e[3])),mid=(top+bot)/2,hh=(bot-top)/2;
   let s=ttl('Duración de cada episodio (temporadas)')+`<text x="${W}" y="10" text-anchor="end" style="font-size:10.5px;font-weight:700"><tspan style="fill:${FC.N}">▲ El Niño</tspan> <tspan style="fill:${FC.L}">▼ La Niña</tspan></text><line x1="0" x2="${W}" y1="${mid}" y2="${mid}" stroke="${css('--line')}"/>`;
   E.forEach((e,k)=>{const q=ease(p*1.6-k/n*.6),h=e[3]/mx*(hh-2)*q,up=e[0]==='N';
     s+=`<g data-t="${FN[e[0]]}, ${e[1]} a ${e[2]}: ${e[3]} temporadas; pico ${e[4]>0?'+':''}${fmt(e[4],2)} °C"><rect x="${k*bw}" y="${top}" width="${bw}" height="${bot-top}" fill="transparent"/><rect x="${k*bw+.6}" y="${up?mid-h:mid}" width="${Math.max(1,bw-1.2)}" height="${h}" rx="1" fill="${FC[e[0]]}"/></g>`;});
   return s+`<text class="ax" x="0" y="${H-1}">1950</text><text class="ax" x="${W}" y="${H-1}" text-anchor="end">2026</text>`;},
 p=>{const f=figs[4],W=f.clientWidth,H=f.clientHeight,top=18,bot=H-14,gw=(W-16)/3,Y=v=>top+(2.8-v)/4.8*(bot-top),y0=Y(0);
   let s=ttl('ONI en tres episodios del cuaderno (°C)');
   D.h.forEach(([nm,sr],g)=>{const x0=g*(gw+8),n=sr.length,X=k=>x0+k/(n-1)*gw,m=Math.max(2,Math.round(ease(p*1.3-g*.15)*n));let d='';
     for(let k=0;k<m;k++)d+=(k?'L':'M')+X(k).toFixed(1)+' '+Y(sr[k][2]).toFixed(1);
     const ex=sr.reduce((a,b)=>Math.abs(b[2])>Math.abs(a[2])?b:a),col=ex[2]>0?FC.N:FC.L;
     s+=`<line x1="${x0}" x2="${x0+gw}" y1="${y0}" y2="${y0}" stroke="${css('--line')}"/><path d="${d}" fill="none" stroke="${col}" stroke-width="1.8"/><text class="ax" x="${x0+gw/2}" y="${H-2}" text-anchor="middle" style="font-size:10px">${nm}</text>`;
     sr.forEach((v,k)=>s+=`<g data-t="${v[0]} ${v[1]}: ${v[2]>0?'+':''}${fmt(v[2],2)} °C"><rect x="${X(k)-gw/n/2}" y="${top}" width="${gw/n}" height="${bot-top}" fill="transparent"/></g>`);
     if(m===n){const k=sr.indexOf(ex);s+=`<circle cx="${X(k)}" cy="${Y(ex[2])}" r="3" fill="${col}"/><text x="${Math.min(X(k)+5,x0+gw-30)}" y="${Y(ex[2])+(ex[2]>0?-4:-5)}" style="font-size:10px;font-weight:700;fill:${col}">${ex[2]>0?'+':''}${fmt(ex[2],2)}</text>`;}});
   return s;},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,top=20,bot=H-14,L=D.last,n=L.length,bw=W/n,Y=v=>top+(2.7-v)/3.5*(bot-top),y0=Y(0);
   let s=ttl('Últimas 12 temporadas (°C)')+`<line x1="0" x2="${W}" y1="${y0}" y2="${y0}" stroke="${css('--line')}"/><line x1="0" x2="${W}" y1="${Y(.5)}" y2="${Y(.5)}" stroke="${FC.N}" stroke-dasharray="3 3"/><line x1="0" x2="${W}" y1="${Y(-.5)}" y2="${Y(-.5)}" stroke="${FC.L}" stroke-dasharray="3 3"/>`;
   L.forEach((v,k)=>{const q=ease(p*1.6-k*.06),y=y0+(Y(v[2])-y0)*q,x=k*bw+2;
     s+=`<g data-t="${v[0]} ${v[1]}: ${v[2]>0?'+':''}${fmt(v[2],2)} °C · ${FN[v[3]]}"><rect x="${k*bw}" y="${top}" width="${bw}" height="${bot-top}" fill="transparent"/><rect x="${x}" y="${Math.min(y,y0)}" width="${bw-4}" height="${Math.abs(y-y0)}" rx="2" fill="${FC[v[3]]}"/></g><text class="ax" x="${k*bw+bw/2}" y="${H-2}" text-anchor="middle" style="font-size:${bw<30?8:9.5}px">${v[0]}</text>`;});
   if(p>.95){const v=L[n-1];s+=`<text x="${W-2}" y="${Y(v[2])-3}" text-anchor="end" style="font-weight:700;font-size:10.5px;fill:${FC.N}">+${fmt(v[2],2)}</text>`;}
   return s;}];
"""

CMD = r"""const CMD=[['c','# en una terminal (macOS, Linux o Git Bash en Windows)'],['','git clone https://github.com/scr-ungrd/cuadernos-reproducibles-crc000.git'],['','cd cuadernos-reproducibles-crc000'],['c','# entorno'],['','conda env create -f environment.yml'],['','conda activate cuaderno-reproducible'],['c','# cuaderno (descarga el ONI de la NOAA)'],['','jupyter lab notebooks/01_enos.ipynb'],['c','# sitio y PDF (requiere Node 22 y mystmd)'],['','myst build --html && myst build --typst'],['ok','✓ listo: sitio y article.pdf']];"""
