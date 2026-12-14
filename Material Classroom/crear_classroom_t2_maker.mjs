// Crea un Classroom NOU només per al 2n trimestre de Maker 1r ESO (SA4, SA5 i SA6), amb una
// tasca per lliurar cada pràctica dels «passos autònoms» i una «🏁 Entrega final» per SA.
//
// Les dades surten del repo del curs (font única): Classes/SA4-6/Practica_*.md i Ruta_alumnat.md.
// Cada tasca porta l'enllaç a la pàgina de la pràctica (espai alumnat de la web), la pregunta,
// l'objectiu i el que s'ha d'entregar (la línia 📔 del pas «Apunta i guarda»).
//
// Ús (des de Material Classroom/):
//   node crear_classroom_t2_maker.mjs            -> simulació (no crea res)
//   node crear_classroom_t2_maker.mjs --aplica   -> crea el curs (PROVISIONED), temes, materials i tasques (DRAFT)
// Idempotent: el curs nou es desa a resultats_classroom_t2_maker.json i, si es torna a executar,
// només crea el que falti (per títol). Les tasques es creen en DRAFT i sense categoria de nota
// (l'API no la deixa posar): el docent les publica quan toca i hi posa la categoria T2 a mà.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { google } from 'googleapis';
import { getAuthClient, ambReintents } from './_form_sa_lib.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(__dirname, '../../Curs 2627 1 ESO Maker');
const WEB = 'https://tomeu-cd100.github.io/maker-1ESO-2627/alumnat/classes';
const CURS_ORIGINAL = '870550164488';            // Maker 1r ESO 26/27 (d'on es copia «Sempre a mà»)
const TEMA_SEMPRE_A_MA = '870603472613';
const RESULTATS = path.join(__dirname, 'resultats_classroom_t2_maker.json');
const APLICA = process.argv.includes('--aplica');

const SA = [
  { n: 4, carpeta: 'SA4_Del_2D_al_3D', tema: 'SA4 · El rusc agafa volum (3D)' },
  { n: 5, carpeta: 'SA5_Modelatge_3D_funcional', tema: 'SA5 · Una peça per a tu' },
  { n: 6, carpeta: 'SA6_Repte_disseny_3D', tema: 'SA6 · Dissenyem per a algú ⭐' },
];

// ---------- lectura del markdown ----------
const net = (s) => s.replace(/\*\*/g, '').replace(/`/g, '').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
  .replace(/\s+/g, ' ').trim();
const linia = (md, re) => { const m = md.match(re); return m ? net(m[1]) : ''; };
function paragrafDes(md, inici) {
  const i = md.indexOf(inici);
  if (i < 0) return '';
  const fi = md.indexOf('\n\n', i);
  return net(md.slice(i + inici.length, fi < 0 ? undefined : fi));
}
const urlPagina = (sa, fitxer) =>
  `${WEB}/${sa.carpeta.toLowerCase()}/${fitxer.replace(/\.md$/, '').toLowerCase()}.html`;

function practiques(sa) {
  const dir = path.join(REPO, 'Classes', sa.carpeta);
  return fs.readdirSync(dir)
    .filter(f => /^Practica_\d+_.*\.md$/.test(f))
    .sort((a, b) => parseInt(a.split('_')[1]) - parseInt(b.split('_')[1]))
    .map(f => {
      const md = fs.readFileSync(path.join(dir, f), 'utf8');
      const num = parseInt(f.split('_')[1]);
      const nom = linia(md, /^# Pràctica \d+ · (.+)$/m);
      const pregunta = linia(md, /^❓ \*\*La pregunta:\*\* (.+)$/m);
      const objectiu = linia(md, /^🎯 \*\*Avui aconseguiràs:\*\* (.+)$/m);
      const diari = paragrafDes(md, '📔 ');
      const titol = `SA${sa.n} · P${num} · ${nom}`;
      const descripcio = [
        `❓ ${pregunta}`, `🎯 ${objectiu}`, '',
        '📖 Obre la pràctica (l\'enllaç de sota) i fes els passos en ordre.', '',
        `📤 Què has d'entregar aquí: ${diari}`,
        'Fes-ne una foto o una captura i penja-la: «Afegeix o crea» → «Fitxer» (o la càmera de l\'app ' +
        'de Classroom). Si és en paper, fotografia la pàgina del quadern. Després, prem «Entrega».',
      ].join('\n');
      return { titol, descripcio, url: urlPagina(sa, f), etiqueta: `Pràctica ${num} · ${nom}` };
    });
}

function entregaFinal(sa) {
  const md = fs.readFileSync(path.join(REPO, 'Classes', sa.carpeta, 'Ruta_alumnat.md'), 'utf8');
  const i = md.indexOf('## 🏁 Entrega final');
  const j = md.indexOf('\n## ', i + 5);
  const bloc = md.slice(i, j < 0 ? undefined : j);
  const items = bloc.split('\n').filter(l => /^\d+\. /.test(l)).map(l => '• ' + net(l.replace(/^\d+\. /, '')));
  return {
    titol: `SA${sa.n} · 🏁 Entrega final`,
    descripcio: ['Quan hagis acabat totes les pràctiques de la ruta, entrega aquí:', ...items, '',
      'Penja les fotos o els fitxers: «Afegeix o crea» → «Fitxer». Després, prem «Entrega».'].join('\n'),
    url: `${WEB}/${sa.carpeta.toLowerCase()}/index.html`, etiqueta: `Ruta de la SA${sa.n}`,
  };
}

// ---------- pla ----------
const pla = SA.map(sa => ({
  ...sa,
  material: { titol: `SA${sa.n} · La ruta de la SA — obre-la aquí 🧭`, url: `${WEB}/${sa.carpeta.toLowerCase()}/index.html`,
              descripcio: 'La portada de la SA: les pràctiques en ordre, les banderes 🚩 de cada sessió i l\'entrega final.' },
  tasques: [...practiques(sa), entregaFinal(sa)],
}));

console.log(`${APLICA ? 'APLICANT' : 'SIMULACIÓ'} · curs nou «Maker - 1r ESO - T2 · Curs 26/27»\n`);
for (const sa of pla) {
  console.log(`▸ ${sa.tema}\n   [material] ${sa.material.titol}`);
  sa.tasques.forEach(t => console.log(`   [tasca] ${t.titol}`));
}
const total = pla.reduce((a, s) => a + s.tasques.length, 0);
console.log(`\nTotal: ${total} tasques (DRAFT) + ${pla.length} materials de ruta + «🧰 Sempre a mà» copiat del curs actual.`);
if (!APLICA) {
  console.log('\nExemple de descripció:\n---\n' + pla[0].tasques[0].descripcio + '\n---');
  console.log('\nRes creat. Afegeix --aplica per crear-ho.');
  process.exit(0);
}

// ---------- aplicar ----------
const classroom = google.classroom({ version: 'v1', auth: await getAuthClient() });
const res = fs.existsSync(RESULTATS) ? JSON.parse(fs.readFileSync(RESULTATS, 'utf8')) : {};
const desa = () => fs.writeFileSync(RESULTATS, JSON.stringify(res, null, 2));

if (!res.courseId) {
  const c = await ambReintents(() => classroom.courses.create({ requestBody: {
    name: 'Maker - 1r ESO - T2 · Curs 26/27', section: '2n trimestre · SA4-SA6', ownerId: 'me',
    descriptionHeading: 'Aula Maker 1r ESO · 2n trimestre',
    description: 'SA4 El rusc agafa volum · SA5 Una peça per a tu · SA6 Dissenyem per a algú. ' +
      'Una tasca per pràctica: fes la pràctica a la web i entrega aquí la foto del diari.',
    courseState: 'PROVISIONED' } }), 'crear el curs');
  res.courseId = c.data.id; res.url = c.data.alternateLink; res.enrollmentCode = c.data.enrollmentCode; desa();
  console.log(`✅ Curs creat: ${res.url}`);
} else console.log(`= Curs ja creat: ${res.url}`);
const courseId = res.courseId;

// temes: el darrer creat surt a dalt → es creen del final al principi
const temesExist = (await ambReintents(() => classroom.courses.topics.list({ courseId }), 'llistar temes')).data.topic || [];
const temaId = {};
for (const nom of [...pla.map(s => s.tema)].reverse().concat('🧰 Sempre a mà')) {
  const t = temesExist.find(x => x.name === nom) ||
    (await ambReintents(() => classroom.courses.topics.create({ courseId, requestBody: { name: nom } }), `tema ${nom}`)).data;
  temaId[nom] = t.topicId;
}
console.log('✅ Temes a punt');

const llista = async (fn, camp) => {
  let out = [], pageToken;
  do {
    const r = await ambReintents(() => fn({ courseId, pageSize: 100, pageToken, courseWorkMaterialStates: undefined }), 'llistar');
    out = out.concat(r.data[camp] || []); pageToken = r.data.nextPageToken;
  } while (pageToken);
  return out;
};
const titolsMat = new Set((await llista(o => classroom.courses.courseWorkMaterials.list({ ...o, courseWorkMaterialStates: ['PUBLISHED', 'DRAFT'] }), 'courseWorkMaterial')).map(m => m.title));
const titolsTasca = new Set((await llista(o => classroom.courses.courseWork.list({ ...o, courseWorkStates: ['PUBLISHED', 'DRAFT'] }), 'courseWork')).map(m => m.title));

// 🧰 Sempre a mà: còpia dels materials del curs actual (els formularis passen a enllaç)
const orig = (await ambReintents(() => classroom.courses.courseWorkMaterials.list({ courseId: CURS_ORIGINAL, pageSize: 100 }), 'materials originals')).data.courseWorkMaterial || [];
const sempre = orig.filter(m => m.topicId === TEMA_SEMPRE_A_MA).reverse();
for (const m of sempre) {
  if (titolsMat.has(m.title)) continue;
  const materials = (m.materials || []).map(x => x.link ? { link: { url: x.link.url } }
    : x.driveFile ? { driveFile: { driveFile: { id: x.driveFile.driveFile.id } } }
    : x.youtubeVideo ? { youtubeVideo: { id: x.youtubeVideo.id } }
    : x.form ? { link: { url: x.form.formUrl } } : null).filter(Boolean);
  await ambReintents(() => classroom.courses.courseWorkMaterials.create({ courseId, requestBody: {
    title: m.title, description: m.description, materials, state: 'PUBLISHED', topicId: temaId['🧰 Sempre a mà'] } }), `material ${m.title}`);
  console.log(`  + 🧰 ${m.title}`);
}

for (const sa of pla) {
  const topicId = temaId[sa.tema];
  // tasques: la darrera creada surt a dalt → de l'entrega final cap a la P1; el material de la ruta, al final (a dalt de tot)
  for (const t of [...sa.tasques].reverse()) {
    if (titolsTasca.has(t.titol)) { console.log(`  = ${t.titol}`); continue; }
    await ambReintents(() => classroom.courses.courseWork.create({ courseId, requestBody: {
      title: t.titol, description: t.descripcio, workType: 'ASSIGNMENT', state: 'DRAFT', topicId,
      materials: [{ link: { url: t.url } }] } }), `tasca ${t.titol}`);
    console.log(`  + ${t.titol}`);
  }
  if (!titolsMat.has(sa.material.titol)) {
    await ambReintents(() => classroom.courses.courseWorkMaterials.create({ courseId, requestBody: {
      title: sa.material.titol, description: sa.material.descripcio, state: 'PUBLISHED', topicId,
      materials: [{ link: { url: sa.material.url } }] } }), `material ${sa.material.titol}`);
    console.log(`  + ${sa.material.titol}`);
  }
}
res.creat = new Date().toISOString(); desa();
console.log(`\n✅ Fet. Curs (PROVISIONED, cal acceptar-lo a Classroom): ${res.url}\n   Codi de classe: ${res.enrollmentCode}`);
