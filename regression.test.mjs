import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
function luminance(hex) {
  return hex.slice(1).match(/../g).map(x => parseInt(x, 16) / 255).reduce((sum, c, i) =>
    sum + [0.2126, 0.7152, 0.0722][i] * (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4), 0)
}
for (const mode of ['light', 'dark']) {
  const { tokens } = JSON.parse(readFileSync(new URL('./themes/' + mode + '.json', import.meta.url)))
  for (const name of ['muted', 'tab-inactive']) {
    const [low, high] = ['', '-foreground'].map(suffix => luminance(tokens['--' + name + suffix])).sort((a,b) => a-b)
    assert.ok((high + 0.05) / (low + 0.05) >= 4.5)
  }
}
