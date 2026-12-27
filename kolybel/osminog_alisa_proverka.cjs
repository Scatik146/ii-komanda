// osminog_alisa_proverka.cjs - тесты osminog_alisa.pl на swipl-wasm, когда SWI-Prolog не стоит.
// Запуск из корня ii-komanda: node kolybel/osminog_alisa_proverka.cjs <drakon-graf>/site/experiments/prolog/lib
const fs = require('fs');
const path = require('path');
const { podnyat } = require('./resheniya_proverka.cjs');

const FAJLY = ['kolybel/reshenie.pl', 'kolybel/osminog_alisa.pl', 'kolybel/osminog_alisa_test.pl', 'logika/kniga/prolog/bazis.pl'];

// polozhit: файл репозитория -> тот же путь в памяти Пролога
function polozhit(swipl, fajl) {
  swipl.FS.mkdirTree('/' + path.dirname(fajl));
  swipl.FS.writeFile('/' + fajl, fs.readFileSync(path.join(__dirname, '..', fajl), 'utf8'));
}

async function glavnoe(lib) {
  const swipl = await podnyat(path.resolve(lib));
  FAJLY.forEach((f) => polozhit(swipl, f));
  const testy = swipl.prolog.query("consult('/kolybel/osminog_alisa_test.pl')").once().success
    && swipl.prolog.query('run_tests').once().success === true;
  console.log('тесты щупальца Алисы: ' + (testy ? 'прошли' : 'НЕ ПРОШЛИ'));
  process.exitCode = testy ? 0 : 1;
}

glavnoe(process.argv[2]);
