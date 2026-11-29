"""Construye dashboard_crc002.html y dashboard_crc003.html a partir del tablero de referencia de CRC001.

Reutiliza sin cambios el CSS, los utilitarios (formato, rampas, tooltip, animador), la función de barras,
la terminal, el reinicio al abrir el desplegable y el recorrido; reemplaza el contenido de cada cuaderno.
"""
import os
import sys
from pathlib import Path

RV = Path(__file__).resolve().parent                      # _templates/resumen-visual/
# Carpeta que contiene los clones cuadernos-reproducibles-crcNNN (por defecto, la que contiene a CRC000)
BASE = Path(os.environ.get('CRC_BASE', RV.parents[2]))
ref = (BASE / 'cuadernos-reproducibles-crc001/data/final/dashboard_crc001.html').read_text(encoding='utf-8')


def cut(a, b):
    i = ref.index(a)
    return ref[i:ref.index(b, i)]


CSS = ref[ref.index('<style>'):ref.index('</style>')]
HEAD = cut('const RM=', '/* KPIs */')
BARS = cut('function bars(', 'const SC=')
PLAY = cut('const playT=', '/* Terminal */')
_old = "p=>{figs[k].querySelector('svg').innerHTML=f(p);}"
_new = "p=>{if(!figs[k].clientWidth)return;figs[k].querySelector('svg').innerHTML=f(p);}"  # no dibujar con tamaño 0 (desplegable cerrado)
if _new not in PLAY:  # la referencia de CRC001 ya trae la corrección desde el 2026-11-29
    assert _old in PLAY
    PLAY = PLAY.replace(_old, _new)
TAIL = cut("const tm=R.querySelector('.tm')", '</script>')

EXTRA_CSS = """
#crcd{--land:#e4dfd3}
html.dark #crcd{--land:#2b3756}
#crcd .rpx{height:9px;border-radius:3px;margin:4px 0 2px}
"""

UTIL_JS = r"""
/* utilitarios de los gráficos */
const ttl=(t,x=0,a='start',c)=>`<text x="${x}" y="10" text-anchor="${a}" style="font-weight:700;font-size:11px${c?';fill:'+c:''}">${t}</text>`;
const star=(x,y,r,f)=>{let d='';for(let k=0;k<10;k++){const a=-Math.PI/2+k*Math.PI/5,q=k%2?r*.45:r;d+=(k?'L':'M')+(x+q*Math.cos(a)).toFixed(1)+' '+(y+q*Math.sin(a)).toFixed(1);}return `<path d="${d}Z" fill="${f}" stroke="#fff" stroke-width="1"/>`;};
"""

KP_JS = r"""
const kp=R.querySelector('.kp');kp.innerHTML=KP.map(([v,t,d,pf])=>`<div><b data-v="${v}" data-d="${d||0}" data-p="${pf||''}">0</b><span>${t}</span></div>`).join('');
anim(kp,p=>kp.querySelectorAll('b').forEach(b=>{const v=+b.dataset.v,d=+b.dataset.d,x=v*ease(p);b.textContent=b.dataset.p+fmt(d?x:Math.round(x),d);}),1500);
"""

FLOW_JS = r"""
const flEl=$('crcd-flow');
function drawFlow(){const W=flEl.clientWidth,H=flEl.clientHeight,ns=SRC.length,np=PH.length,sw=W*.33,pw=W*.33,px=W*.42,rx=W*.82,rw=W*.18,bh=Math.min(24,H/6.6),
  sy=k=>4+k*(H-bh-8)/(ns-1),py=k=>4+k*(H-bh-8)/(np-1),ry=H/2-bh;
  const pa=(a,b)=>{const m=(a[0]+b[0])/2;return `M${a[0]} ${a[1]}C${m} ${a[1]},${m} ${b[1]},${b[0]} ${b[1]}`;};let s='';
  E3.forEach((a,k)=>{s+=`<path class="ed" style="stroke:#8a93a6;opacity:.55" d="${pa([sw,sy(a)+bh/2],[rx,ry+bh*1.5])}"/>`;});
  E1.forEach(([a,b],k)=>{s+=`<path class="ed" id="crcd-e${k}" d="${pa([sw,sy(a)+bh/2],[px,py(b)+bh/2])}"/><circle class="dt" r="3" fill="#0279b0"><animateMotion dur="${2.2+k%3*.4}s" begin="${k*.3}s" repeatCount="indefinite"><mpath href="#crcd-e${k}"/></animateMotion></circle>`;});
  E2.forEach((b,k)=>{s+=`<path class="ed" id="crcd-g${k}" style="stroke:#d8572a" d="${pa([px+pw,py(b)+bh/2],[rx,ry+bh])}"/><circle class="dt" r="3.5" fill="#d8572a"><animateMotion dur="2s" begin="${k*.5}s" repeatCount="indefinite"><mpath href="#crcd-g${k}"/></animateMotion></circle>`;});
  SRC.forEach((t,k)=>s+=`<rect class="nd" x="0" y="${sy(k)}" width="${sw}" height="${bh}" rx="5"/><text x="6" y="${sy(k)+bh/2+4}">${t}</text>`);
  PH.forEach((t,k)=>s+=`<rect class="nd" style="stroke:#0279b0" x="${px}" y="${py(k)}" width="${pw}" height="${bh}" rx="5"/><text x="${px+6}" y="${py(k)+bh/2+4}">${t}</text>`);
  s+=`<rect class="nd" style="stroke:#9e1f1a;stroke-width:2" x="${rx}" y="${ry}" width="${rw}" height="${bh*2}" rx="6"/><text x="${rx+6}" y="${ry+bh*.8}" style="font-weight:700;fill:#9e1f1a">F6</text><text x="${rx+6}" y="${ry+bh*1.6}">${RES}</text>`;
  flEl.querySelector('svg').innerHTML=s;}
new ResizeObserver(drawFlow).observe(flEl);
"""

TILES_JS = r"""
const gr=R.querySelector('.gr');
gr.insertAdjacentHTML('beforeend',T.map((c,k)=>`<div class="tl${c.pa?' pa':''}" data-i="${k}"><div class="lb">${c.l}${c.pa?`<span class="tg">${c.pa}</span>`:''}</div><div class="row"><div class="bg">${c.b}</div><div class="tx">${c.t}</div></div><div class="fg"><svg></svg></div><div class="nt">${c.n}</div></div>`).join(''));
gr.insertAdjacentHTML('beforeend',`<div class="tl rp5" data-i="r"><div><div class="lb">Reprodúcelo en tu equipo</div>
<ul>${RPB}</ul>
<div class="lk">Código: <a href="${REPO}">${REPO.replace('https://','')}</a></div>
<button class="ctl" id="crcd-copy" style="margin-top:8px">Copiar comandos</button></div><div class="tm" aria-label="Comandos para reproducir el cuaderno"></div></div>`);
const tiles=[...gr.querySelectorAll('.tl[data-i]')].filter(t=>/\d/.test(t.dataset.i)),figs=tiles.map(t=>t.querySelector('.fg'));
"""


def page(code, badge, h4, map_block, flow_text, doi, data_json, js_body, cmd,
         warn='Ejercicio sin validar por personas expertas: no usar para tomar decisiones.', link=None):
    link = link or f'<a href="https://doi.org/{doi}">DOI {doi}</a>'
    return f"""<div id="crcd">
{CSS.replace('Dashboard CRC001', f'Dashboard {code}')}{EXTRA_CSS}</style>
<div class="tip" role="status"></div>
<div class="hd">
  <span class="bd">{badge}</span>
  <h4>{h4}</h4>
  <div class="kp"></div>
</div>
<div class="gr">
  <svg class="ov" aria-hidden="true"></svg>
  {map_block}
  <div class="tl fl" data-i="f"><div class="lb">Flujo del análisis</div><div class="tx">{flow_text}</div><div class="fg" id="crcd-flow"><svg></svg></div></div>
</div>
<div class="ft"><span class="wr">{warn}</span>
  <span><button class="ctl" id="crcd-tour" aria-pressed="true">Pausar recorrido</button> · {link}</span></div>
<script>
(()=>{{
const R=[...document.querySelectorAll('[id=crcd]')].find(d=>!d.dataset.ok);if(!R)return;R.dataset.ok=1;const $=id=>R.querySelector('#'+id);
const D={data_json};
{HEAD}{js_body}
{cmd}
{TAIL}</script>
</div>
"""


def construir(n):
    spec = __import__(f'spec_crc{n}')
    out = page(**spec.PAGE, data_json=(RV / 'datos' / f'd{n}.json').read_text(encoding='utf-8'),
               js_body=UTIL_JS + spec.KP + KP_JS + spec.MAP_JS + spec.T + FLOW_JS + TILES_JS + BARS + spec.DR_JS + PLAY, cmd=spec.CMD)
    dest = BASE / f'cuadernos-reproducibles-crc{n}/data/final/dashboard_crc{n}.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding='utf-8')
    print(dest, round(len(out.encode()) / 1024, 1), 'KB')


if __name__ == '__main__':
    sys.path.insert(0, str(RV))
    for n in sys.argv[1:] or ['000', '002', '003']:
        construir(n)
