#!/usr/bin/env node
/**
 * Foto fija de una página HTML (1080×1920, 1920×1080 con --formato horizontal o 1080×1350 con --formato carrusel) en el
 * segundo t, con el mismo contrato que capturar.ts (__listo, __seek). --css agrega estilos a la página antes de la foto.
 *   node cli/animaciones/foto.ts pagina.html salida.png [t=0] [--transparente] [--formato horizontal|carrusel] [--css '…']
 */
import { chromium } from 'playwright-core'
import { existsSync, readdirSync } from 'node:fs'
import { homedir } from 'node:os'
import { join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import process from 'node:process'

const args = process.argv.slice(2)
const fi = args.indexOf('--formato')
const formato = fi >= 0 ? args.splice(fi, 2)[1] : 'vertical'
const ci = args.indexOf('--css')
const css = ci >= 0 ? args.splice(ci, 2)[1] : ''
const VISTAS: Record<string, { width: number; height: number }> = {
  vertical: { width: 1080, height: 1920 },
  horizontal: { width: 1920, height: 1080 },
  carrusel: { width: 1080, height: 1350 },
}
const transp = args.includes('--transparente')
const [html, out, tS] = args.filter((a) => a !== '--transparente')
if (!html || !out || !existsSync(html)) {
  console.error('Uso: node cli/animaciones/foto.ts pagina.html salida.png [t] [--transparente] [--formato horizontal|carrusel] [--css …]')
  process.exit(1)
}
let exe = process.env.CHROME_PATH ?? ''
const cache = join(homedir(), 'Library/Caches/ms-playwright')
if (!exe && existsSync(cache))
  for (const d of readdirSync(cache).filter((d) => d.startsWith('chromium')).sort().reverse()) {
    const p = join(cache, d, 'chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing')
    if (existsSync(p)) {
      exe = p
      break
    }
  }
const b = await chromium.launch({ executablePath: exe || undefined, headless: true })
try {
  const page = await b.newPage({ viewport: VISTAS[formato] ?? VISTAS.vertical })
  await page.goto(pathToFileURL(resolve(html)).href, { waitUntil: 'load', timeout: 60000 })
  if (css) await page.addStyleTag({ content: css })
  await page.evaluate(() => document.fonts.ready)
  await page.evaluate(() => (window as unknown as { __listo?: Promise<void> }).__listo)
  await page.evaluate((ms) => {
    for (const a of document.getAnimations()) {
      a.pause()
      a.currentTime = ms
    }
    ;(window as unknown as { __seek?: (s: number) => void }).__seek?.(ms / 1000)
  }, Number(tS || 0) * 1000)
  await page.screenshot({ path: resolve(out), omitBackground: transp })
  console.log(`✔ ${resolve(out)}`)
} finally {
  await b.close()
}
