# Generador del resumen visual

Scripts que producen el tablero interactivo (`data/final/dashboard_crcNNN.html`) de cada cuaderno de la serie, según el procedimiento de `SKILL_resumen-visual-crc.md` (skill `resumen-visual-crc`). El tablero va en un desplegable antes de la primera sección del artículo, solo en la web.

## Archivos

| Archivo | Qué hace |
|---|---|
| `construir.py` | Arma `dashboard_crcNNN.html` a partir del tablero de referencia de CRC001 (CSS, utilitarios, barras, terminal, recorrido) y de la especificación de cada cuaderno. |
| `spec_crcNNN.py` | Contenido de un cuaderno: encabezado, contadores, mapa o panel principal, flujo, las seis fases, texto de «Reprodúcelo» y comandos. |
| `datos_crcNNN.py` | Extrae los datos del cuaderno a `datos/dNNN.json` (menos de 100 KB). Se ejecuta **desde la carpeta del repositorio de ese cuaderno**. |
| `datos/dNNN.json` | Datos ya extraídos; permiten reconstruir el tablero sin repetir la extracción. |
| `probar.py` | Abre cada tablero en Chrome con Playwright a 1280 y 390 px, dentro de un desplegable como el de MyST, y cuenta los errores de JavaScript. Las capturas van a la carpeta temporal del sistema. |

CRC001 no tiene especificación: su tablero se escribió a mano y es la referencia de la que parten los demás.

## Uso

Los clones `cuadernos-reproducibles-crcNNN` deben estar en la misma carpeta que este repositorio (o se indica otra con la variable `CRC_BASE`).

```bash
# 1. datos (solo si cambian): desde el repositorio del cuaderno
cd ../cuadernos-reproducibles-crc003
python ../cuadernos-reproducibles-crc000/_templates/resumen-visual/datos_crc003.py

# 2. tableros: escribe data/final/dashboard_crcNNN.html en cada repositorio
python ../cuadernos-reproducibles-crc000/_templates/resumen-visual/construir.py 003   # o sin argumentos: 000, 002 y 003

# 3. prueba en el navegador (requiere playwright y Google Chrome)
python ../cuadernos-reproducibles-crc000/_templates/resumen-visual/probar.py 003
```

Después de reconstruir un tablero hay que **actualizar la salida guardada** de la celda `resumen-visual` del cuaderno que lo muestra (`notebooks/00_resumen_visual.ipynb` en CRC000 y CRC002, `sismicidad-colombia.ipynb` en CRC003, `article.ipynb` en CRC001): el sitio usa las salidas guardadas, porque `myst build` no ejecuta los cuadernos sin `--execute`.

## Fuentes de los datos

- **CRC000:** el ONI de la NOAA CPC, que se descarga en cada ejecución (o se pasa un archivo local como argumento). La NOAA revisa las temporadas recientes, así que el tablero dice la fecha de descarga; actualízala en `spec_crc000.py` si se regenera.
- **CRC002:** `notebooks/output/resultados.npz`, que produce el cuaderno 2 y no se versiona; hay que ejecutar la simulación antes.
- **CRC003:** los catálogos de `data/` y `ficha_sismica_cordoba.json`; los contornos de países se descargan de Natural Earth (dominio público) en un commit fijo.

## Cuaderno nuevo

Copia una especificación parecida (`spec_crc002.py` si el panel principal es un ráster, `spec_crc003.py` si son puntos, `spec_crc000.py` si es una serie de tiempo) y un script de datos. Ajusta los textos solo con cifras del cuaderno (regla 1 del skill) y ejecuta los pasos de arriba.
