// resheniya_proverka.cjs — тесты resheniya.pl на swipl-wasm и сверка слов учителя с подлинником.
// Запуск из корня ii-komanda: node kolybel/resheniya_proverka.cjs <drakon-graf>/site/experiments/prolog/lib [слово вопроса]
const fs = require('fs');
const path = require('path');

const KOREN = path.join(__dirname, '..');
const FAJLY = ['resheniya.pl', 'resheniya_test.pl'];

// podnyat: загрузить swipl-wasm под Node
function podnyat(lib) {
  const kod = fs.readFileSync(path.join(lib, 'swipl-web.js'), 'utf8') + ';module.exports = SWIPL;';
  const modul = { exports: {} };
  new Function('module', 'exports', 'require', '__dirname', kod)(modul, modul.exports, require, lib);
  return modul.exports({ arguments: ['-q'], locateFile: (f) => path.join(lib, f) });
}

// zagruzit: положить файлы и загрузить тесты вместе со знаниями
function zagruzit(swipl) {
  FAJLY.forEach((f) => swipl.FS.writeFile('/' + f, fs.readFileSync(path.join(__dirname, f), 'utf8')));
  const otvet = swipl.prolog.query("consult('/resheniya_test.pl')").once().success;
  return otvet;
}

// vse: все ответы на запрос
function vse(swipl, zapros) {
  const otvet = [];
  for (const r of swipl.prolog.query(zapros)) otvet.push(r);
  return otvet;
}

// mesto: где искать слова: у решения рNN — его строка таблицы, у остальных — весь файл
function mesto(r) {
  const tekst = fs.readFileSync(path.join(KOREN, r.М), 'utf8');
  const nomer = /^р(\d+)$/.exec(r.И);
  return nomer ? tekst.split('\n').find((s) => s.startsWith('| Р' + nomer[1] + ' |')) || '' : tekst;
}

// est_v_fajle: слова стоят на своём месте дословно; один перенос в файле считается пробелом, через пустую строку - нет
function est_v_fajle(r) {
  return mesto(r).split(/\n[ \t]*\n/).some((kusok) => kusok.replace(/ *\n */g, ' ').includes(r.С));
}

// sverit: решения, чьих слов в подлиннике нет
function sverit(swipl) {
  const vsego = vse(swipl, 'решили(И, _, _, С, М)');
  const plohie = vsego.filter((r) => !est_v_fajle(r));
  console.log('слова учителя: ' + (vsego.length - plohie.length) + ' из ' + vsego.length);
  plohie.forEach((r) => console.log('  НЕТ В ФАЙЛЕ ' + r.И + ' → ' + r.М));
  return plohie.length === 0;
}

// sprosit: что решали раньше по слову
function sprosit(swipl, slovo) {
  const zapros = "distinct(И, (раньше('" + slovo + "', И, Д, _), решили(И, _, Суть, _, М)))";
  console.log('есть_ли(' + slovo + '): ' + vse(swipl, "есть_ли('" + slovo + "', Т)").map((r) => r.Т)[0]);
  vse(swipl, zapros).forEach((r) => console.log('  ' + r.Д + ' ' + r.И + ': ' + r.Суть + ' → ' + r.М));
}

// svyazi: все факты Пролога и его ответ на каждое слово базы — для сверки с Питоном (iskat.py --proverit)
function svyazi(swipl) {
  const otvet = {};
  vse(swipl, 'distinct(С-И, раньше(С, И, _, _))').forEach((r) => (otvet[r.С] = otvet[r.С] || []).push(r.И));
  const fakty = {
    решили: vse(swipl, 'решили(А, Б, В, Г, Д)').map((r) => [r.А, r.Б, r.В, r.Г, r.Д]),
    про: vse(swipl, 'про(А, Б)').map((r) => [r.А, r.Б]),
    зовут: vse(swipl, 'зовут(А, Б)').map((r) => [r.А, r.Б]),
    уточняет: vse(swipl, 'уточняет(А, Б)').map((r) => [r.А, r.Б]),
  };
  console.log('СВЯЗИ ' + JSON.stringify({ СЛОВА: otvet, ФАКТЫ: fakty }));
}

// glavnoe: загрузка, тесты, сверка слов, вопрос
async function glavnoe(lib, slovo) {
  const swipl = await podnyat(path.resolve(lib));
  const zagruzheno = zagruzit(swipl);
  const testy = zagruzheno && swipl.prolog.query('run_tests').once().success === true;
  console.log('тесты: ' + (testy ? 'прошли' : 'НЕ ПРОШЛИ'));
  const slova = sverit(swipl);
  if (slovo && slovo !== '--vse') sprosit(swipl, slovo);
  if (slovo === '--vse') svyazi(swipl);
  process.exitCode = testy && slova ? 0 : 1;
}

if (require.main === module) glavnoe(process.argv[2], process.argv[3]);
module.exports = { podnyat, vse };
