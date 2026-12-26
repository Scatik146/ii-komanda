// kuda_proverka.cjs - тесты kuda.pl на swipl-wasm и все пары слово-полка для сверки с Питоном (iskat.py --proverit).
// Запуск из корня ii-komanda: node kolybel/kuda_proverka.cjs <drakon-graf>/site/experiments/prolog/lib
const fs = require('fs');
const path = require('path');
const { podnyat, vse } = require('./resheniya_proverka.cjs');

const FAJLY = ['../komanda/derevo/derevo.pl', 'resheniya.pl', 'kuda.pl', 'kuda_test.pl'];

async function glavnoe(lib) {
  const swipl = await podnyat(path.resolve(lib));
  FAJLY.forEach((f) => swipl.FS.writeFile('/' + path.basename(f), fs.readFileSync(path.join(__dirname, f), 'utf8')));
  const testy = swipl.prolog.query("consult('/kuda_test.pl')").once().success && swipl.prolog.query('run_tests').once().success === true;
  console.log('тесты указателя тем: ' + (testy ? 'прошли' : 'НЕ ПРОШЛИ'));
  console.log('ПАРЫ ' + JSON.stringify(vse(swipl, 'distinct(С-П, полка_слова(С, П))').map((r) => [r.С, r.П])));
  process.exitCode = testy ? 0 : 1;
}

glavnoe(process.argv[2]);
