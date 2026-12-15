// Копия собранного сайта для SourceCraft Sites: наши адреса GitHub → SourceCraft; чужие (remko/waforth, npm) не трогаем.
// Замок: в копии SourceCraft — ни одного нашего адреса GitHub, в сайте GitHub — ни одного адреса SourceCraft; иначе код 1.
// Общий для всех репозиториев с сайтом (учитель 15.12 23:34: «так должно работать во всех репозиториях»); образец — drakon-graf tools/site.mjs.
//   node sajt-sc.mjs <сайт GitHub> <копия SourceCraft>      например: node sajt-sc.mjs _site _site-sc
import { cpSync, rmSync, readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const ТЕКСТ = /\.(html|js|mjs|txt|md|xml|json|webmanifest|svg|css)$|(^|\/)(NOTICE|LICENSE|README|AUTHORS)$/;   // и файлы без расширения (NOTICE)
const НАШ_GITHUB = /github\.com\/Scatik146|scatik146\.github\.io/i;
const SOURCECRAFT = /sourcecraft\./i;

// наСорсКрафт: текст → тот же текст с адресами и подписями SourceCraft
export function наСорсКрафт(т) {
  return т
    .replaceAll('scatik146.github.io', 'scatik146.sourcecraft.site')   // и без https: подписи листов для печати
    .replace(/https:\/\/github\.com\/Scatik146\/([\w.-]+)\/(?:blob|tree)\/main\/([^\s"'<>)#?]*)(#[^\s"'<>)]*)?/g,
      (_, репо, путь, якорь) => `https://sourcecraft.dev/scatik146/${репо}/browse/${путь}?rev=main${якорь ?? ''}`)
    .replace(/https:\/\/github\.com\/Scatik146\/([\w.-]+?)(?:\.git)?(?:#readme)?(?=[\s"'<>)]|$)/g,
      (_, репо) => `https://sourcecraft.dev/scatik146/${репо}`)
    .replace(/https:\/\/github\.com\/Scatik146(?=[\s"'<>)\/]|$)\/?/g, 'https://sourcecraft.dev/scatik146')
    .replace(/(?<![\/\w.])github\.com\/Scatik146/gi, 'sourcecraft.dev/scatik146')   // подпись без https (teacher-workpad lib/drakon-graf, 16.12)
    .replaceAll('на GitHub', 'на SourceCraft')
    .replaceAll('>GitHub<', '>SourceCraft<');
}

// обойти: папка → список путей всех файлов
function обойти(папка) {
  return readdirSync(папка, { withFileTypes: true, recursive: true })
    .filter(ф => ф.isFile()).map(ф => `${ф.parentPath ?? ф.path}/${ф.name}`);
}

// утечки: папка, образец → текстовые файлы, где образец есть
export function утечки(папка, образец) {
  return обойти(папка).filter(ф => ТЕКСТ.test(ф) && образец.test(readFileSync(ф, 'utf8')));
}

// собрать: сайт GitHub → копия SourceCraft; ошибки замка — списком
export function собрать(из, в) {
  rmSync(в, { recursive: true, force: true });
  cpSync(из, в, { recursive: true });
  for (const ф of обойти(в).filter(ф => ТЕКСТ.test(ф))) writeFileSync(ф, наСорсКрафт(readFileSync(ф, 'utf8')));
  return { вSC: утечки(в, НАШ_GITHUB), вGH: утечки(из, SOURCECRAFT) };
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [из, в] = process.argv.slice(2);
  if (!из || !в) { console.error('запуск: node sajt-sc.mjs <сайт GitHub> <копия SourceCraft>'); process.exit(2); }
  const { вSC, вGH } = собрать(из, в);
  if (вSC.length || вGH.length) {
    console.error('ОШИБКА ссылок. GitHub в копии SourceCraft:', вSC, 'SourceCraft в сайте GitHub:', вGH);
    process.exit(1);
  }
  console.log('копия для SourceCraft собрана в', в, '— ссылки проверены');
}
