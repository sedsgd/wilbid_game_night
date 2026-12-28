// Refait les PDF de documents/ à partir de leurs pages web, avec Chromium sans interface (Playwright).
//
//   npm install playwright && npx playwright install chromium     (une seule fois)
//   node documents/sources/pdf.js                 tous les PDF
//   node documents/sources/pdf.js mj lettre       seulement ceux nommés : mj, proposition, lettre
//
// Le format de page vient de la règle @page de chaque document (A4, ou 16:9 pour le dossier de partenariat).
// Les lettres sortent sans destinataire (?blank) et datées du jour : l'adresse se remplit dans la page web avant un envoi précis.
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const DOCS = path.join(__dirname, '..');
const JOBS = {
  mj: [['dossier-mj/index.html', '', 'dossier-mj/Wilbid-dossier-maitre-du-jeu.pdf']],
  proposition: [['proposition/index.html', '', 'proposition/Wilbid-dossier-partenariat.pdf']],
  lettre: [
    ['lettre-sponsoring/index.html', '?blank', 'lettre-sponsoring/Wilbid-lettre-sponsoring-FR.pdf'],
    ['lettre-sponsoring/index.html', '?blank&lang=de', 'lettre-sponsoring/Wilbid-Sponsoringanfrage-DE.pdf'],
  ],
};

(async () => {
  const want = process.argv.slice(2);
  const unknown = want.filter(k => !JOBS[k]);
  if (unknown.length) { console.error('Inconnu : ' + unknown.join(', ') + '. Choix : ' + Object.keys(JOBS).join(', ')); process.exit(1); }
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const key of want.length ? want : Object.keys(JOBS)) {
    for (const [src, query, out] of JOBS[key]) {
      await page.goto(pathToFileURL(path.join(DOCS, src)).href + query, { waitUntil: 'load' });
      // Polices et images chargées avant d'imprimer, sinon le PDF sort avec une police de secours.
      await page.evaluate(async () => {
        await document.fonts.ready;
        await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
      });
      await page.pdf({ path: path.join(DOCS, out), preferCSSPageSize: true, printBackground: true });
      console.log(out);
    }
  }
  await browser.close();
})();
