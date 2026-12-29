// voprosy.cjs - тесты базы вердиктов на SWI-Prolog. Запуск: node voprosy.cjs <папка lib> [цель]
const fs = require('fs'), path = require('path');
const lib = path.resolve(process.argv[2]);
const spisok = (m, cel) => m.prolog.query(`findall(X, ${cel}, L)`).once().L;
async function main() {
  const m = await require(path.join(lib, 'swipl-web.js'))({ arguments: ['-q'], locateFile: (f) => path.join(lib, f) });
  for (const f of ['verdikty.pl', 'voprosy.pl']) { m.FS.writeFile('/' + f, fs.readFileSync(path.join(__dirname, f), 'utf8')); m.prolog.query(`consult('/${f}')`).once(); }
  const vse = spisok(m, 'clause(тест(X), _)'), da = spisok(m, 'тест(X)');
  vse.forEach((t) => console.log((da.includes(t) ? 'да  ' : 'НЕТ ') + t));
  console.log(`тестов ${da.length} из ${vse.length}`);
  if (process.argv[3]) console.log(spisok(m, process.argv[3]).join(', '));
  process.exitCode = vse.length === 7 && da.length === 7 ? 0 : 1;
}
main();
