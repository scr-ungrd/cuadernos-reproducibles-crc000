import os,sys,asyncio,tempfile
from pathlib import Path
from playwright.async_api import async_playwright
G=Path(__file__).resolve().parent
B=Path(os.environ.get('CRC_BASE',G.parents[2]))
O=Path(tempfile.gettempdir())/'resumen-visual-capturas'; O.mkdir(exist_ok=True)
async def main():
  async with async_playwright() as pw:
    br=await pw.chromium.launch(channel='chrome')
    for n in sys.argv[1:] or ['000','002','003']:
      frag=(B/f'cuadernos-reproducibles-crc{n}/data/final/dashboard_crc{n}.html').read_text()
      html=f'<!doctype html><meta charset="utf-8"><body style="font-family:Helvetica,Arial,sans-serif;max-width:820px;margin:0 auto;padding:10px"><details class="myst-dropdown"><summary><span class="myst-dropdown-header-title">Resumen visual interactivo del cuaderno</span></summary>{frag}</details></body>'
      p=O/f'p{n}.html';p.write_text(html)
      for w in [1280,390]:
        pg=await br.new_page(viewport={'width':w,'height':900});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
        await pg.goto(p.as_uri());await pg.click('summary');await pg.wait_for_timeout(5000)
        await pg.screenshot(path=str(O/f'{n}_{w}.png'),full_page=True)
        sw=await pg.evaluate('document.documentElement.scrollWidth')
        print(n,w,'errores:',len(errs),errs[:3],'scrollWidth',sw)
        await pg.close()
    await br.close()
asyncio.run(main())
