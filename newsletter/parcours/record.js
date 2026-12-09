// Enregistre la vidéo du parcours de Camille (scène newsletter/parcours/stage.html), en temps réel.
// Usage (serveur lancé à la racine : python3 -m http.server 8765) : node newsletter/parcours/record.js <dossier-de-sortie>
const { chromium } = require('playwright');
const OUT = process.argv[2];
(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 }, recordVideo: { dir: OUT, size: { width: 1920, height: 1080 } } });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  const W = (ms) => p.waitForTimeout(ms);
  await p.goto('http://127.0.0.1:8765/newsletter/parcours/stage.html'); await p.evaluate(() => document.fonts.ready);
  const frame = () => p.frame({ url: /./ }) && p.frames().find((f) => f !== p.mainFrame());
  const tap = async (x, y) => { await p.evaluate(([a, c]) => tapAt(a, c, true), [x, y]); await W(380); await p.evaluate(() => tapAt(0, 0, false)); await W(150); };
  const rect = async (sel) => frame().evaluate((s) => { const e = document.querySelector(s); if (!e) return null; e.scrollIntoView({ block: 'nearest' }); const r = e.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }, sel);
  const scroll = async (to, ms) => {
    const from = await frame().evaluate(() => scrollY); const n = Math.max(1, Math.round(ms / 40));
    for (let i = 1; i <= n; i++) { const t = i / n, e = t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
      await frame().evaluate((v) => scrollTo(0, v), from + (to - from) * e); await W(40); }
  };
  const top = async (sel, off = 0) => frame().evaluate(([s, o]) => { const e = [...document.querySelectorAll('h2')].find((h) => h.textContent.includes(s)); return e ? e.getBoundingClientRect().top + scrollY - o : 0; }, [sel, off]);

  // 1. en boutique : la carte, puis l'appareil photo qui la scanne
  await p.evaluate(() => { setStep(1); card(true); cam('on'); }); await W(3200);
  await p.evaluate(() => cam('on scan')); await W(1300);
  await p.evaluate(() => cam('on scan found')); await W(1400);
  await tap(195, 728);
  // 2. inscription
  await p.evaluate(() => setSrc('inscription.html')); await p.evaluate(() => { cam(''); setStep(2); }); await W(1600);
  let r = await rect('#prenom'); await tap(r.x, r.y); await frame().locator('#prenom').pressSequentially('Camille', { delay: 120 });
  r = await rect('#email'); await tap(r.x, r.y); await frame().locator('#email').pressSequentially('camille@exemple.fr', { delay: 85 });
  r = await rect('#ok'); await tap(r.x, r.y); await frame().locator('#ok').check(); await W(400);
  r = await rect('button'); await tap(r.x, r.y); await frame().evaluate(() => document.querySelector('form').requestSubmit()); await W(2800);
  // 3. trois semaines plus tard
  await p.evaluate(() => { skip(true); setStep(3); card(false); }); await W(3000);
  await p.evaluate(() => setSrc('mail.html')); await p.evaluate(() => skip(false)); await W(1500);
  await frame().evaluate(() => notify()); await W(2600);
  await tap(195, 345); await frame().evaluate(() => showInbox()); await W(1300);
  await frame().evaluate(() => highlight()); await tap(195, 150); await W(300);
  // 4. la newsletter
  await p.evaluate(() => { setStep(4); return setSrc('../apres-visite-demo.html'); }); await W(2200);
  await scroll(await top('Reprendre', 30), 2400); await W(1200);
  await scroll(await top('Vichyssois', 30), 2200); await W(2400);
  await scroll(await top('souvenir', 30), 2400); await W(2200);
  await scroll(await top('morceau', 260), 2200); await W(1800);
  await scroll(await top('Reprendre', 30), 2600); await W(900);
  // 5. rachat : bouton Menthe, fiche produit, quantité, ajout au panier
  r = await frame().evaluate(() => { const a = [...document.querySelectorAll('a')].find((x) => x.textContent.trim().startsWith('Menthe')); const q = a.getBoundingClientRect(); return { x: q.left + q.width / 2, y: q.top + q.height / 2 }; });
  await p.evaluate(() => setStep(5)); await tap(r.x, r.y);
  await p.evaluate(() => setSrc('../../produit.html?f=boite-lions-pastilles&v=11942')); await W(3600);
  await scroll(await frame().evaluate(() => { const e = document.querySelector('.fiche-buy'); return e.getBoundingClientRect().top + scrollY - 420; }), 1400); await W(700);
  r = await rect('.fiche-buy .qty-btn[data-step="1"]'); await W(600); await tap(r.x, r.y); await frame().locator('.fiche-buy .qty-btn[data-step="1"]').click(); await W(900);
  r = await rect('.fiche-add'); await W(500); await tap(r.x, r.y); await W(1600);
  await p.evaluate(() => end(true)); await W(4500);
  await ctx.close(); await b.close();
  console.log(JSON.stringify({ errors: errs }));
})();
