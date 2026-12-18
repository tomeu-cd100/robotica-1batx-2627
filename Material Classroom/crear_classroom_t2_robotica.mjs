// Crea un Classroom NOU només per al 2n trimestre de Robòtica 1r Batx (SA4, SA5 i SA6), copiant
// del curs actual (config.js) el material vigent del format «passos autònoms»:
//   - per pràctica: la tasca del formulari (33 punts) i la tasca «Foto» (sense nota);
//   - per SA: l'«Entrega final», el qüestionari de conceptes i el de repàs;
//   - un tema general del T2: dossier i muntatge del MeArm, quadern T2, Producte T2 i Prova T2.
// NO es copien les tasques velles: «Fitxa base», «Pràctica avaluable» ni les còpies del tema MeArm.
//
// Ús (des de Material Classroom/):
//   node crear_classroom_t2_robotica.mjs            -> simulació (no crea res)
//   node crear_classroom_t2_robotica.mjs --aplica   -> crea el curs (PROVISIONED), temes, materials i tasques (DRAFT)
// Idempotent: el curs nou es desa a resultats_classroom_t2_robotica.json i, si es torna a executar,
// només crea el que falti (per títol). Les tasques es creen en DRAFT i sense categoria de nota
// (l'API no la deixa posar). Els formularis passen com a ENLLAÇ: Classroom no n'importa les notes
// (l'API no permet adjuntar un Form); si cal, es tornen a adjuntar des de Google Drive a mà.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { google } from 'googleapis';
import { getAuthClient, ambReintents } from './_form_sa_lib.js';
import { COURSE_ID as CURS_ORIGINAL } from './config.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const RESULTATS = path.join(__dirname, 'resultats_classroom_t2_robotica.json');
const APLICA = process.argv.includes('--aplica');

const NOM_CURS = 'Robòtica - 1r Batx - T2 · Curs 26/27';
const TEMA_GENERAL = '🦾 T2 · El braç MeArm i l\'avaluació';
const SA = [4, 5, 6];

// Del tema general: títols exactes que es copien (en aquest ordre).
const GENERAL_MATERIALS = [
  '🦾 MeArm · Dossier del braç (pins, calendari i rúbrica)',
  '🔧 MeArm · Guia de muntatge pas a pas',
  'Quadern Tècnic T2',
];
const GENERAL_TASQUES = [
  'Producte T2 · El braç robòtic MeArm 🦾',
  'Prova pràctica T2 · «Control climàtic + estació remota»',
];

const classroom = google.classroom({ version: 'v1', auth: await getAuthClient() });

async function totes(fn, camp, courseId, estats) {
  let out = [], pageToken;
  do {
    const r = await ambReintents(() => fn({ courseId, pageSize: 100, pageToken, ...estats }), `llistar ${camp}`);
    out = out.concat(r.data[camp] || []); pageToken = r.data.nextPageToken;
  } while (pageToken);
  return out;
}
const llistaTasques = (courseId) => totes(o => classroom.courses.courseWork.list(o), 'courseWork', courseId,
  { courseWorkStates: ['PUBLISHED', 'DRAFT'] });
const llistaMaterials = (courseId) => totes(o => classroom.courses.courseWorkMaterials.list(o), 'courseWorkMaterial', courseId,
  { courseWorkMaterialStates: ['PUBLISHED', 'DRAFT'] });

// ---------- lectura del curs original ----------
const temesOrig = (await ambReintents(() => classroom.courses.topics.list({ courseId: CURS_ORIGINAL, pageSize: 100 }), 'temes')).data.topic || [];
const tasquesOrig = await llistaTasques(CURS_ORIGINAL);
const materialsOrig = await llistaMaterials(CURS_ORIGINAL);

const numPractica = (t) => parseInt((t.title.match(/Pràctica (\d+)/) || [])[1] || '0');
const pla = SA.map(n => {
  const tema = temesOrig.find(t => t.name.startsWith(`SA${n} · `));
  if (!tema) throw new Error(`No trobo el tema de la SA${n}`);
  const delTema = tasquesOrig.filter(t => t.topicId === tema.topicId);
  const practiques = delTema.filter(t => new RegExp(`^SA${n} · Pràctica \\d+ · `).test(t.title));
  const fotos = delTema.filter(t => new RegExp(`^Foto · SA${n} · Pràctica \\d+ · `).test(t.title));
  const tasques = practiques.sort((a, b) => numPractica(a) - numPractica(b))
    .flatMap(p => [p, ...fotos.filter(f => numPractica(f) === numPractica(p))]);
  for (const re of [/ · Entrega final$/, / · Qüestionari de conceptes$/, / · Qüestionari de repàs/]) {
    const t = delTema.find(x => x.title.startsWith(`SA${n} · `) && re.test(x.title));
    if (t) tasques.push(t); else console.warn(`⚠️ SA${n}: no trobo ${re}`);
  }
  return { tema: tema.name, tasques, materials: [] };
});
const general = {
  tema: TEMA_GENERAL,
  materials: GENERAL_MATERIALS.map(tt => materialsOrig.find(m => m.title === tt) || console.warn(`⚠️ no trobo el material «${tt}»`)).filter(Boolean),
  tasques: GENERAL_TASQUES.map(tt => tasquesOrig.find(m => m.title === tt) || console.warn(`⚠️ no trobo la tasca «${tt}»`)).filter(Boolean),
};
const temes = [general, ...pla];

// ---------- resum ----------
console.log(`${APLICA ? 'APLICANT' : 'SIMULACIÓ'} · curs nou «${NOM_CURS}» (copiat de ${CURS_ORIGINAL})\n`);
for (const t of temes) {
  console.log(`▸ ${t.tema}`);
  t.materials.forEach(m => console.log(`   [material] ${m.title}`));
  t.tasques.forEach(x => console.log(`   [tasca] ${x.title} · ${x.maxPoints ?? 'sense nota'}`));
}
const nT = temes.reduce((a, t) => a + t.tasques.length, 0), nM = temes.reduce((a, t) => a + t.materials.length, 0);
console.log(`\nTotal: ${nT} tasques (DRAFT) + ${nM} materials (PUBLISHED) en ${temes.length} temes.`);
if (!APLICA) { console.log('\nRes creat. Afegeix --aplica per crear-ho.'); process.exit(0); }

// ---------- aplicar ----------
const res = fs.existsSync(RESULTATS) ? JSON.parse(fs.readFileSync(RESULTATS, 'utf8')) : {};
const desa = () => fs.writeFileSync(RESULTATS, JSON.stringify(res, null, 2));

if (!res.courseId) {
  const c = await ambReintents(() => classroom.courses.create({ requestBody: {
    name: NOM_CURS, section: '2n trimestre · SA4-SA6', ownerId: 'me',
    descriptionHeading: 'Robòtica 1r Batx · 2n trimestre: el braç robòtic MeArm',
    description: 'SA4 Moviment: servos, motors i ponts H · SA5 micro:bit i MicroPython · SA6 Sistemes de control. ' +
      'Per a cada pràctica: fes els passos a la web, respon el formulari i penja la foto.',
    courseState: 'PROVISIONED' } }), 'crear el curs');
  res.courseId = c.data.id; res.url = c.data.alternateLink; res.enrollmentCode = c.data.enrollmentCode; desa();
  console.log(`✅ Curs creat: ${res.url}`);
} else console.log(`= Curs ja creat: ${res.url}`);
const courseId = res.courseId;

// temes: el darrer creat surt a dalt → es creen del final al principi
const temesExist = (await ambReintents(() => classroom.courses.topics.list({ courseId }), 'llistar temes')).data.topic || [];
const temaId = {};
for (const t of [...temes].reverse()) {
  const e = temesExist.find(x => x.name === t.tema) ||
    (await ambReintents(() => classroom.courses.topics.create({ courseId, requestBody: { name: t.tema } }), `tema ${t.tema}`)).data;
  temaId[t.tema] = e.topicId;
}
console.log('✅ Temes a punt');

const titolsTasca = new Set((await llistaTasques(courseId)).map(x => x.title));
const titolsMat = new Set((await llistaMaterials(courseId)).map(x => x.title));
const adjunts = (m) => (m.materials || []).map(x => x.link ? { link: { url: x.link.url } }
  : x.driveFile ? { driveFile: { driveFile: { id: x.driveFile.driveFile.id } } }
  : x.youtubeVideo ? { youtubeVideo: { id: x.youtubeVideo.id } }
  : x.form ? { link: { url: x.form.formUrl } } : null).filter(Boolean);

for (const t of temes) {
  const topicId = temaId[t.tema];
  // la darrera creada surt a dalt → tasques de la darrera a la primera, i els materials al final (a dalt de tot)
  for (const x of [...t.tasques].reverse()) {
    if (titolsTasca.has(x.title)) { console.log(`  = ${x.title}`); continue; }
    const body = { title: x.title, description: x.description, workType: 'ASSIGNMENT', state: 'DRAFT', topicId,
      materials: adjunts(x) };
    if (x.maxPoints) body.maxPoints = x.maxPoints;
    await ambReintents(() => classroom.courses.courseWork.create({ courseId, requestBody: body }), `tasca ${x.title}`);
    console.log(`  + ${x.title}`);
  }
  for (const m of [...t.materials].reverse()) {
    if (titolsMat.has(m.title)) { console.log(`  = ${m.title}`); continue; }
    await ambReintents(() => classroom.courses.courseWorkMaterials.create({ courseId, requestBody: {
      title: m.title, description: m.description, state: 'PUBLISHED', topicId, materials: adjunts(m) } }), `material ${m.title}`);
    console.log(`  + ${m.title}`);
  }
}
res.creat = new Date().toISOString(); desa();
console.log(`\n✅ Fet. Curs (PROVISIONED, cal acceptar-lo a Classroom): ${res.url}\n   Codi de classe: ${res.enrollmentCode}`);
