// Carrossel Desafio Estoico — Mente Mulher Estoica (Sharp + SVG)
// Uso: node create_carousel.js <foto-da-autora.png> [--validate-only]
// A foto da autora NÃO fica no repositório; a pasta saida/ é ignorada pelo git.
const sharp = require('../../node_modules/sharp');
const fs = require('fs'); const path = require('path');
const C = JSON.parse(fs.readFileSync(path.join(__dirname, 'conteudo.json'), 'utf8'));
const [W, H] = C.formato; const M = 96; const OUT = path.join(__dirname, 'saida');
const COR = { preto:'#0D0D0D', grafite:'#1A1817', off:'#F2EBDD', papel:'#EFE8DA', ouro:'#C9A05F', ouroEsc:'#9C7438',
  cinza:'#B9B0A3', cinzaEsc:'#6B645C', tinta:'#1E1C1A' };
// EB Garamond: a Cormorant variável desenha mal o "ê" no renderizador SVG do Sharp (testado em 15/12/2026).
const FONT = { serif:['EB Garamond',500,'normal'], serifB:['EB Garamond',500,'normal'],
  serifI:['EB Garamond',400,'italic'], sans:['Montserrat',500,'normal'], sansB:['Montserrat',700,'normal'] };
const PANGO = { serif:'EB Garamond Medium', serifB:'EB Garamond Medium', serifI:'EB Garamond Italic',
  sans:'Montserrat Medium', sansB:'Montserrat Bold' };
const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const erros = [];
async function largura(t, f, s, ls = 0) {
  const { info } = await sharp({ text: { text: esc(t), font: `${PANGO[f]} ${s}`, dpi: 72 } }).png().toBuffer({ resolveWithObject: true });
  return info.width + ls * t.length;
}
function txt(x, y, t, f, s, cor, extra = '') {
  const [fam, w, st] = FONT[f];
  return `<text x="${x}" y="${y}" font-family="${fam}" font-weight="${w}" font-style="${st}" font-size="${s}" fill="${COR[cor]||cor}" ${extra}>${esc(t)}</text>`;
}
async function checa(n, t, f, s, max, ls = 0) {
  if (/[—–]/.test(t)) erros.push(`card ${n}: travessão em "${t}"`);
  const w = await largura(t, f, s, ls); if (w > max) erros.push(`card ${n}: "${t}" ${w}px > ${max}px`);
}
function moldura(n, claro) {
  const c = claro ? COR.ouroEsc : COR.ouro, r = claro ? COR.cinzaEsc : COR.cinza;
  return txt(M, 132, C.marca, 'sansB', 22, c, 'letter-spacing="5"') +
    `<rect x="${M}" y="152" width="70" height="3" fill="${c}"/>` +
    txt(M, H - 72, C.assinatura, 'sans', 24, r) +
    txt(W - M, H - 72, `${String(n).padStart(2,'0')} / 07`, 'sans', 22, r, 'text-anchor="end" letter-spacing="3"');
}
async function linhas(card, x, y, max, claro, seco = false) {
  let s = '';
  for (const l of card) {
    if (l.filete) { y += 34; s += `<rect x="${x}" y="${y}" width="90" height="3" fill="${claro?COR.ouroEsc:COR.ouro}"/>`; y += 40; continue; }
    y += (l.gap || 0) + Math.round(l.s * 1.08);
    let xx = x;
    if (l.num) { s += txt(x, y - Math.round(l.s*0.12), l.num, 'sansB', 24, claro?COR.ouroEsc:COR.ouro, 'letter-spacing="2"'); xx = x + 70; }
    if (!seco) await checa(card.n, l.t, l.f, l.s, max - (xx - x));
    s += txt(xx, y, l.t, l.f, l.s, l.c);
  }
  return { s, y };
}
async function fundoFoto(foto) {
  const alt = H, larg = Math.round(576 / 1024 * alt);
  const base = await sharp(foto).resize({ height: alt }).extend({ right: W - larg, extendWith: 'copy' }).toBuffer();
  const grad = `<svg width="${W}" height="${H}"><defs>
    <linearGradient id="h" x1="0" x2="1"><stop offset="0.38" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.45"/></linearGradient>
    <linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.85"/><stop offset="0.1" stop-color="#000" stop-opacity="0.6"/><stop offset="0.22" stop-color="#000" stop-opacity="0"/><stop offset="0.85" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.45"/></linearGradient></defs>
    <rect width="${W}" height="${H}" fill="url(#h)"/><rect width="${W}" height="${H}" fill="url(#v)"/></svg>`;
  return sharp(base).composite([{ input: Buffer.from(grad) }]).png().toBuffer();
}
async function card(c, foto) {
  let fundo, svg = '', claro = false;
  if (c.tipo === 'foto') {
    fundo = await fundoFoto(foto);
    const X = 560, { s, y } = await linhas(Object.assign(c.linhas, { n: c.n }), X, 300, W - M - X, false); svg += s;
    if (c.nota) svg += txt(X, y + 90, c.nota, 'sans', 26, 'cinza', 'letter-spacing="3"');
    if (c.botao) { const by = y + 50; svg += `<rect x="${X}" y="${by}" width="360" height="84" rx="42" fill="${COR.ouro}"/>` +
      txt(X + 180, by + 54, c.botao, 'sansB', 30, COR.tinta, 'text-anchor="middle" letter-spacing="3"'); }
  } else {
    claro = c.tipo === 'papel';
    fundo = await sharp({ create: { width: W, height: H, channels: 3, background: claro ? COR.papel : (c.n % 2 ? COR.grafite : COR.preto) } }).png().toBuffer();
    if (c.tipo === 'contraste') {
      const { s, y } = await linhas(Object.assign(c.titulo, { n: c.n }), M, 330, W - 2 * M, false); svg += s;
      const top = y + 90, cw = (W - 2 * M - 40) / 2;
      c.colunas.forEach((col, i) => {
        const x = M + i * (cw + 40), forte = i === 0;
        svg += `<rect x="${x}" y="${top}" width="${cw}" height="420" fill="${forte ? '#2A2623' : 'none'}" stroke="${forte ? COR.ouro : '#4A4540'}" stroke-width="2"/>`;
        svg += txt(x + 40, top + 76, col.rotulo, 'sansB', 24, forte ? COR.ouro : COR.cinza, 'letter-spacing="4"');
        col.itens.forEach((it, k) => { svg += txt(x + 40, top + 170 + k * 88, it, 'serifI', 44, forte ? 'off' : 'cinza'); });
      });
      for (const col of c.colunas) for (const it of col.itens) await checa(c.n, it, 'serifI', 44, cw - 80);
      svg += txt(M, top + 520, c.credito, 'sans', 22, COR.cinza, 'letter-spacing="3"');
      await checa(c.n, c.credito, 'sans', 22, W - 2 * M, 3);
    } else {
      const ls = Object.assign(c.linhas, { n: c.n });
      const alto = (await linhas(ls, M, 0, W - 2 * M, claro, true)).y + (c.fatos ? 40 + c.fatos.length * 62 : 0) + (c.nota2 ? 70 : 0);
      const y0 = Math.round(220 + (1180 - 220 - alto) / 2) - 30;
      const { s, y } = await linhas(ls, M, y0, W - 2 * M, claro); svg += s;
      if (c.fatos) c.fatos.forEach((f, i) => { svg += txt(M, y + 40 + i * 62, '◆', 'sans', 18, COR.ouroEsc) + txt(M + 40, y + 40 + i * 62, f, 'sansB', 28, COR.tinta, 'letter-spacing="3"'); });
      if (c.fatos) for (const f of c.fatos) await checa(c.n, f, 'sansB', 28, W - 2 * M - 40, 3);
      if (c.nota2) svg += txt(M, y + 70, c.nota2, 'sans', 28, 'cinza');
    }
  }
  svg = `<svg width="${W}" height="${H}" xmlns="http://www.w3.org/2000/svg">${svg}${moldura(c.n, claro)}</svg>`;
  return sharp(fundo).composite([{ input: Buffer.from(svg) }]).png().toBuffer();
}
(async () => {
  const foto = process.argv[2]; const so = process.argv.includes('--validate-only');
  if (!foto || !fs.existsSync(foto)) throw new Error('Informe o caminho da foto da autora (fica fora do repositório).');
  fs.mkdirSync(OUT, { recursive: true }); const bufs = [];
  for (const c of C.cards) { const b = await card(c, foto); bufs.push(b);
    if (!so) await sharp(b).removeAlpha().toFile(path.join(OUT, `card-${String(c.n).padStart(2,'0')}.png`)); }
  for (const b of bufs) { const m = await sharp(b).metadata(); if (m.width !== W || m.height !== H) erros.push('tamanho errado'); }
  if (erros.length) { console.error('PROBLEMAS:\n' + erros.join('\n')); process.exit(1); }
  if (!so) { const t = 360, th = 450, prev = await Promise.all(bufs.map(b => sharp(b).resize(t, th).toBuffer()));
    await sharp({ create: { width: t * 4 + 50, height: th * 2 + 30, channels: 3, background: '#2b2b2b' } })
      .composite(prev.map((b, i) => ({ input: b, left: 10 + (i % 4) * (t + 10), top: 10 + Math.floor(i / 4) * (th + 10) }))).jpeg({ quality: 88 }).toFile(path.join(OUT, 'previa.jpg')); }
  console.log('OK: 7 cards 1080x1350, sem travessão, sem texto estourando.');
})().catch(e => { console.error(e.message); process.exit(1); });
