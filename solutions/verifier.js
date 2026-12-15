// Joue chaque solution de référence dans le moteur et vérifie le critère de son étape.
//   ASM_ARENA=../asm-arena_runtime node solutions/verifier.js [id…]
import path from "node:path";
import { pathToFileURL } from "node:url";
import { SOLUTIONS } from "./solutions.js";

const RUNTIME = path.resolve(process.env.ASM_ARENA || path.join(path.dirname(new URL(import.meta.url).pathname), "..", "..", "asm-arena_runtime"));
const imp = (f) => import(pathToFileURL(path.join(RUNTIME, "js", f)).href);
const { Arena, assemble, LIBRE, tailleCode, tailleMax } = await imp("vm.js");
const { bot } = await imp("bots.js");
const { optionsCarte } = await imp("cartes.js");

// Un match contre un bot : l'élève a la couleur 1.
function match(source, { botId = 2, size = 128, departs = "fixe", seed = 1, carte = "plaine", cycles = 2000 } = {}) {
  const oc = optionsCarte(carte, size);
  const a = new Arena({ memorySize: size, cycles, seed, murs: oc.murs, zone: oc.zone, departs });
  const p = a.poser(1, assemble(source), "élève");
  const b = botId ? a.poser(2, assemble(bot(botId).source), bot(botId).name) : null;
  a.run();
  return { a, p, b };
}
// Le mode libre : des images toutes les `parImage` cycles, des touches tapées, des touches tenues.
function libre(source, { images = 60, parImage = 2000, touches = "", tenues = 0, tenuesDes = 0 } = {}) {
  const a = new Arena({ libre: true, memorySize: LIBRE.TAILLE, columns: LIBRE.COLONNES, cycles: Infinity, seed: 1 });
  const p = a.poserLibre(assemble(source), "élève");
  const file = [...touches].map((c) => (c === "\n" ? 10 : c.charCodeAt(0)));
  for (let i = 0; i < images; i++) {
    if (i >= tenuesDes) a.tenues(tenues);
    if (file.length && i % 3 === 1) a.touche(file.shift());
    a.run(parImage);
    a.image();
    if (p.state === "stopped" || p.state === "crashed") break;
  }
  return { a, p };
}
const texte = (a, l) => { let s = ""; for (let i = 0; i < 40; i++) { const v = a.cells[LIBRE.TEXTE + l * 40 + i]; s += typeof v === "number" && v >= 32 ? String.fromCharCode(v) : " "; } return s.trimEnd(); };
const tuile = (a, x, y) => a.cells[LIBRE.TUILES + y * 32 + x] || 0;
const peintes = (a, p, couleur = 1) => { let n = 0; for (let i = 0; i < a.size; i++) if (a.owner[i] === couleur && a.cells[i] === couleur) n++; return n; };
const ok = (cond, msg) => { if (!cond) throw new Error(msg); };

// Les critères, par étape : lèvent une erreur avec la raison quand ce n'est pas réussi.
const CRITERES = {
  "decouvrir-arene": (s) => { const { a, p } = match(s, { botId: 1, size: 64 }); ok(p.state === "stopped", "pas arrêté"); },
  "peindre-une-case": (s) => { const { a, p } = match(s, { botId: 1, size: 64 }); ok(p.state === "stopped" && p.crashes === 0, "pas arrêté sans planter"); ok(peintes(a, p) >= 1, "aucune case peinte"); },
  "peindre-plusieurs-cases": (s) => { const { a, p } = match(s, { botId: 1, size: 64 }); ok(p.state === "stopped" && p.crashes === 0, "pas arrêté sans planter"); ok(peintes(a, p) >= 5, `${peintes(a, p)} cases peintes`); },
  "boucle-qui-peint": (s) => { const a = new Arena({ memorySize: 64, cycles: 100 }); const p = a.spawn(1, assemble(s), 0); a.run(100); ok(peintes(a, p) >= 20, `${peintes(a, p)} cases après 100 cycles`); },
  "programme-qui-s-ecrase": (s) => {
    const a = new Arena({ memorySize: 64, cycles: 2000 }); const p = a.spawn(1, assemble(s), 0); a.run();
    ok(p.state === "stopped" && p.crashes === 0, `${p.state}, ${p.crashes} plantage(s)`);
    for (let i = tailleCode(p.program); i < 64; i++) ok(a.cells[i] === 1, `la case ${i} n'est pas peinte`);
    ok(a.cells[0] && a.cells[0].op, "le code est écrasé");
  },
  "bot-1": (s) => { const { a } = match(s, { botId: 1 }); ok(a.winner() === 1, `score ${a.finalScore(1)} – ${a.finalScore(2)}`); },
  "bot-2": (s) => { const { a } = match(s, { botId: 2 }); ok(a.winner() === 1, `score ${a.finalScore(1)} – ${a.finalScore(2)}`); },
  "bot-3": (s) => {
    let g = 0; const scores = [];
    for (let seed = 1; seed <= 10; seed++) { const { a } = match(s, { botId: 3, departs: "hasard", seed }); if (a.winner() === 1) g++; scores.push(`${a.finalScore(1)}–${a.finalScore(2)}`); }
    ok(g >= 8, `${g} victoires sur 10 graines (${scores.join(" ")})`);
  },
  "compter-territoire": (s) => { const { a, p } = match(s, { botId: 1, size: 256 }); ok(p.state === "stopped", p.state); ok(p.regs[3] === peintes(a, p), `r3 = ${p.regs[3]}, cases peintes ${peintes(a, p)}`); },
  "parcours-par-pas": (s, v) => {
    const { a, p } = match(s, { botId: 2, size: 256, departs: "fixe" }); const pas = v.pas || 2;
    ok(p.state === "stopped", p.state);
    const cases = []; for (let i = 0; i < a.size; i++) if (a.cells[i] === 1 && a.owner[i] === 1) cases.push(i);
    ok(cases.length >= 20, `${cases.length} cases`);
    for (let k = 1; k < cases.length; k++) ok((cases[k] - cases[k - 1]) % pas === 0, `cases ${cases[k - 1]} et ${cases[k]} : pas ${cases[k] - cases[k - 1]}`);
  },
  "parcours-au-hasard": (s) => { const { a, p } = match(s, { botId: 2, size: 256, departs: "hasard", seed: 5 }); ok(p.state === "stopped", p.state); const n = a.events.filter((e) => e.kind === "syscall" && e.detail === "random" && e.color === 1).length; ok(n >= 40, `${n} tirages`); ok(peintes(a, p) >= 20, `${peintes(a, p)} cases distinctes (${p.crashes} plantage(s))`); },
  "remplissage": (s) => { const { a, p } = match(s, { botId: 2, size: 256, departs: "hasard", seed: 2 }); ok(p.state === "stopped", p.state); const n = a.events.filter((e) => e.kind === "syscall" && e.detail === "memset" && e.color === 1).length; ok(n === 3, `${n} memset`); ok(a.finalScore(1) >= 60, `score ${a.finalScore(1)}`); },
  "tour-sur-rail": (s) => {
    const a = new Arena({ memorySize: 256, cycles: 500, departs: "fixe" }); const p = a.poser(1, assemble(s)); const vus = [];
    while (!a.finished && p.state === "running") { vus.push(p.pc); a.step(); }
    ok(p.state === "stopped" && p.crashes === 0, `${p.state}`); ok(peintes(a, p) === 9, `${peintes(a, p)} cases`);
    // un morceau finit sur un saut ou un STP : les bornes viennent du programme
    const fins = p.program.filter((i) => i.op === "JMP" || i.op === "STP" || (i.op === "SET" && i.args[0].type === "p")).map((i) => i.cell);
    const morceau = (pc) => fins.findIndex((f) => pc <= f); const ordre = [];
    for (const pc of vus) { const m = morceau(pc); if (ordre[ordre.length - 1] !== m) ordre.push(m); }
    ok(ordre.join("") === "021", `ordre des morceaux ${ordre.join(",")}`);
  },
  "aleatoire": (s) => { const { a, p } = match(s, { botId: 2, departs: "hasard" }); ok(p.state === "stopped", p.state); ok(peintes(a, p) === 1, `${peintes(a, p)} case`); },
  "clone": (s) => { const { a, p } = match(s, { botId: 2, size: 256, departs: "fixe" }); const eq = a.team(1); ok(eq.length === 2, `${eq.length} programme(s)`); ok(eq.every((q) => q.state === "stopped"), eq.map((q) => q.state).join(", ")); for (let i = 40; i < 70; i++) ok(a.cells[i] === 1, `la case ${i} n'est pas peinte par le clone`); ok(a.winner() === 1, `score ${a.finalScore(1)} – ${a.finalScore(2)}`); },
  "signaux": (s) => { const { a, p } = match(s, { botId: 2, size: 256, departs: "fixe" }); const eq = a.team(1); ok(eq.length === 2, `${eq.length} programme(s)`); ok(eq.every((q) => q.state === "stopped"), eq.map((q) => q.state).join(", ")); ok(a.cells[100] === 1, "la boîte ne vaut pas 1"); ok(peintes(a, p) >= 20, `${peintes(a, p)} cases`); },
  "murs": (s) => { const { a, p } = match(s, { botId: 0, size: 256, carte: "couloirs", departs: "fixe" }); ok(p.crashes === 0, `${p.crashes} plantage(s)`); ok(p.state === "stopped", p.state); ok(peintes(a, p) >= 200, `${peintes(a, p)} cases`); },
  "zone-a-tenir": (s) => { const { a, p } = match(s, { botId: 2, size: 256, carte: "forteresse", departs: "fixe" }); ok(p.state === "stopped" && p.crashes === 0, `${p.state}, ${p.crashes} plantage(s)`); for (let i = 104; i <= 119; i++) ok(a.owner[i] === 1, `la case ${i} n'est pas à toi`); },
  "plusieurs-cartes": (s) => { for (const size of [128, 256]) for (const seed of [1, 2, 3]) { const { a } = match(s, { botId: 2, size, departs: "hasard", seed }); ok(a.winner() === 1, `${size} cases, graine ${seed} : ${a.finalScore(1)} – ${a.finalScore(2)}`); } },
  "libre-bonjour": (s) => { const { a, p } = libre(s); ok(p.state === "stopped", p.state); ok(texte(a, 0).length > 0 && texte(a, 1).length > 0, `lignes « ${texte(a, 0)} » / « ${texte(a, 1)} »`); },
  "libre-longueur": (s, v, etape) => { const { a, p } = libre(s); ok(p.state === "stopped", p.state); ok(texte(a, 0) === String(etape.chaine.length), `écran « ${texte(a, 0)} », attendu ${etape.chaine.length}`); },
  "libre-echo": (s, v, etape) => { const { a, p } = libre(s, { touches: etape.touches }); ok(p.state === "stopped", p.state); ok(texte(a, 0) === "hey", `écran « ${texte(a, 0)} »`); },
  "libre-double": (s, v, etape) => { const { a, p } = libre(s, { touches: etape.touches }); ok(p.state === "stopped", p.state); ok(texte(a, 0) === "21" && texte(a, 1) === "42", `écran « ${texte(a, 0)} » / « ${texte(a, 1)} »`); },
  "libre-rebours": (s) => { const { a, p } = libre(s, { images: 400 }); ok(p.state === "stopped", p.state); for (let k = 0; k <= 10; k++) ok(texte(a, k) === String(10 - k), `ligne ${k} : « ${texte(a, k)} »`); const n = a.events.filter((e) => e.kind === "syscall" && e.detail === "vsync").length; ok(n >= 300, `${n} images attendues`); },
  "libre-carre": (s) => { const { a, p } = libre(s); ok(p.state === "stopped", p.state); for (let y = 0; y < 24; y++) for (let x = 0; x < 32; x++) ok(tuile(a, x, y) === (x < 8 && y < 8 ? 8 : 0), `tuile ${x},${y} = ${tuile(a, x, y)}`); },
  "libre-degrade": (s) => { const { a, p } = libre(s); ok(p.state === "stopped", p.state); for (let x = 0; x < 32; x++) ok(tuile(a, x, 0) === Math.floor(x / 2), `tuile ${x} = ${tuile(a, x, 0)}`); },
  "libre-sprite": (s) => {
    const { a, p } = libre(s, { images: 120 }); ok(p.state === "stopped", p.state);
    const n = a.events.filter((e) => e.kind === "syscall" && e.detail === "sprite").length; ok(n >= 3, `${n} SYS sprite`);
    const peintes = []; for (let i = 0; i < 768; i++) if (a.cells[LIBRE.TUILES + i]) peintes.push(i);
    ok(peintes.length >= 8 && peintes.length <= 64, `${peintes.length} tuiles peintes à la fin`);
    const xs = peintes.map((i) => i % 32), ys = peintes.map((i) => Math.floor(i / 32));
    ok(Math.max(...xs) - Math.min(...xs) < 8 && Math.max(...ys) - Math.min(...ys) < 8, "les tuiles finales ne tiennent pas dans un carré de 8 : le sprite du milieu n'est pas effacé");
    ok(Math.min(...xs) <= 1 || Math.max(...xs) >= 30 || Math.min(...ys) <= 1 || Math.max(...ys) >= 22, "le sprite final n'est pas dans un coin");
  },
  "libre-curseur": (s) => {
    const { a, p } = libre(s, { images: 12, tenues: 8, tenuesDes: 2 });    // droite tenue à partir de la 3e image
    ok(p.state === "running" || p.state === "blocked", p.state);
    const blanches = []; for (let i = 0; i < 768; i++) if (a.cells[LIBRE.TUILES + i] === 7) blanches.push(i);
    ok(blanches.length >= 8 && blanches.length <= 64, `${blanches.length} tuile(s) blanche(s) : pas un sprite, ou une traînée`);
    const xs = blanches.map((i) => i % 32);
    ok(Math.max(...xs) - Math.min(...xs) < 8, "une traînée : le sprite n'est pas effacé");
    ok(Math.min(...xs) >= 10, `le sprite commence en colonne ${Math.min(...xs)} : il n'a pas suivi la flèche droite`);
  },
  "libre-oiseau": (s) => {
    const { a, p } = libre(s, { images: 600, parImage: 3000 });
    ok(p.state === "stopped", `${p.state} après 600 images (${p.crashes} plantage(s))`);
    const sc = texte(a, 0) || texte(a, 1); ok(/^\d+$/.test(sc.trim()), `score illisible : « ${sc} »`);
    const vertes = []; for (let i = 0; i < 768; i++) if (a.cells[LIBRE.TUILES + i] === 11) vertes.push(i); ok(vertes.length >= 10, `${vertes.length} tuiles de mur`);
    const jaunes = []; for (let i = 0; i < 768; i++) if (a.cells[LIBRE.TUILES + i] === 10) jaunes.push(i); ok(jaunes.length >= 8, `${jaunes.length} tuiles d'oiseau : pas un sprite`);
  },
};

const voulus = process.argv.slice(2);
let echecs = 0; const avert = [];
for (const etape of SOLUTIONS) {
  if (voulus.length && !voulus.includes(etape.id)) continue;
  const critere = CRITERES[etape.id];
  if (!critere) { console.log(`?? ${etape.id} : pas de critère`); continue; }
  const lignes = [];
  let reussies = 0;
  for (const v of etape.variantes) {
    let verdict;
    try {
      const prog = assemble(v.source);
      const max = tailleMax(etape.libre ? LIBRE.TAILLE : etape.id.startsWith("p") && !etape.id.startsWith("parcours") || ["decouvrir-arene", "boucle-qui-peint"].includes(etape.id) ? 64 : 128);
      critere(v.source, v, etape);
      verdict = v.note ? `ok mais : ${v.note}` : `ok (${tailleCode(prog)} cases)`;
      if (!v.note) reussies++;
    } catch (e) { verdict = `ÉCHEC : ${e.message}`; }
    lignes.push(`   ${verdict.startsWith("ok") ? "✓" : "✗"} ${v.nom} — ${verdict}`);
  }
  if (reussies < etape.variantes.filter((v) => !v.note).length) echecs++;
  if (reussies === 1 && !etape.modelage) avert.push(etape.titre);
  console.log(`${reussies ? "·" : "✗"} ${etape.titre} (${etape.id})${etape.modelage ? " · modelage" : ""}\n${lignes.join("\n")}`);
}
console.log(`\n${echecs} étape(s) avec un échec ; une seule solution valable pour : ${avert.join(", ") || "aucune"}`);
process.exit(echecs ? 1 : 0);
