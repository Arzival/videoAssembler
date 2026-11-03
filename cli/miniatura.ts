/**
 * Miniatura con el motor real de Thumbnail Text Studio (~/Documents/Proyectos/React/minitext), sin tocar ese repo.
 *
 *   node cli/miniatura.ts <base.png> <salida.png> '<cajas JSON>'
 *
 * cajas = [{"text":"12","styleId":"gradient-red-yellow","x":20,"y":36,"width":60,"fontSize":18,"params":{"bgOpacity":0}}]
 * x, y, width: % del lienzo; fontSize: % del alto. Sale a la resolución de la base. Estilos: minitext/src/styles/textStyles.ts.
 * Ojo: el fondo de una caja tapa a la anterior (params.bgOpacity: 0); mrbeast y bold-warning salen huecos en números.
 */
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs'
import { homedir } from 'node:os'
import { join } from 'node:path'

const [base, salida, cajas] = process.argv.slice(2)
if (!base || !salida || !cajas) {
  console.error("Uso: node cli/miniatura.ts base.png salida.png '<cajas JSON>'")
  process.exit(1)
}
const H = homedir()
const MT = process.env.MINITEXT ?? join(H, 'Documents/Proyectos/React/minitext')
const { createServer } = await import(join(MT, 'node_modules/vite/dist/node/index.js'))
const { chromium } = await import('playwright-core')

const ARNES = `
import {createElement as e} from 'react'; import {createRoot} from 'react-dom/client'
import {useCanvasRenderer} from '/src/hooks/useCanvasRenderer.ts'
import {TEXT_STYLES} from '/src/styles/textStyles.ts'
window.TEXT_STYLES=TEXT_STYLES
function A(){ window.render=useCanvasRenderer().renderToCanvas; return null }
const d=document.createElement('div'); document.body.append(d); createRoot(d).render(e(A))`
const srv = await createServer({
  root: MT,
  logLevel: 'error',
  server: { port: 0 },
  plugins: [{ name: 'arnes', enforce: 'pre', resolveId: (i) => (i === '/arnes.js' ? i : null), load: (i) => (i === '/arnes.js' ? ARNES : null) }],
})
await srv.listen()
const url = srv.resolvedUrls.local[0]

let exe = process.env.CHROME_PATH ?? ''
const cache = join(H, 'Library/Caches/ms-playwright')
if (!exe && existsSync(cache))
  for (const d of readdirSync(cache).filter((d) => d.startsWith('chromium')).sort().reverse()) {
    const p = join(cache, d, 'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing')
    if (existsSync(p)) {
      exe = p
      break
    }
  }
const b = await chromium.launch({ executablePath: exe || undefined, headless: true })
const p = await b.newPage()
p.on('pageerror', (e) => console.error('ERR', e.message))
await p.goto(url)
await p.evaluate(() => import('/arnes.js'))
await p.waitForFunction(() => window.render)
const dataUrl = 'data:image/png;base64,' + readFileSync(base).toString('base64')
const boxes = JSON.parse(cajas).map((x, i) => ({ id: String(i), uppercase: true, ...x }))
const png = await p.evaluate(
  async ({ dataUrl, boxes }) => {
    for (const x of boxes) {
      const st = window.TEXT_STYLES.find((t) => t.id === x.styleId)
      if (!st) throw new Error('estilo ' + x.styleId)
      await document.fonts.load(`${st.cssStyle.fontWeight || 400} 100px ${st.cssStyle.fontFamily}`, x.text)
    }
    const im = new Image()
    im.src = dataUrl
    await im.decode()
    return window.render({ url: dataUrl, width: im.naturalWidth, height: im.naturalHeight }, boxes, [])
  },
  { dataUrl, boxes },
)
writeFileSync(salida, Buffer.from(png.split(',')[1], 'base64'))
console.log('✔', salida)
await b.close()
await srv.close()
process.exit(0)
