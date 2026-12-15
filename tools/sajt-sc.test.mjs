// Тест sajt-sc.mjs:  node --test tools/sajt-sc.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { наСорсКрафт, собрать } from './sajt-sc.mjs';

test('адреса: сайт, файл с якорем, репозиторий, профиль; чужие не трогаем', () => {
  assert.equal(наСорсКрафт('https://scatik146.github.io/kal/'), 'https://scatik146.sourcecraft.site/kal/');
  assert.equal(наСорсКрафт('"https://github.com/Scatik146/kal/blob/main/docs/pasy.md#a"'),
    '"https://sourcecraft.dev/scatik146/kal/browse/docs/pasy.md?rev=main#a"');
  assert.equal(наСорсКрафт('<a href="https://github.com/Scatik146/kal">Исходники на GitHub</a>'),
    '<a href="https://sourcecraft.dev/scatik146/kal">Исходники на SourceCraft</a>');
  assert.equal(наСорсКрафт('https://github.com/Scatik146\n'), 'https://sourcecraft.dev/scatik146\n');
  assert.equal(наСорсКрафт('`scatik146.github.io/kal`'), '`scatik146.sourcecraft.site/kal`');
  assert.equal(наСорсКрафт('https://github.com/remko/waforth'), 'https://github.com/remko/waforth');
  assert.equal(наСорсКрафт('<a href="https://github.com/Scatik146/dg">github.com/Scatik146/dg</a>'),
    '<a href="https://sourcecraft.dev/scatik146/dg">sourcecraft.dev/scatik146/dg</a>');
});

test('замок: чистый сайт проходит, SourceCraft в сайте GitHub ловится', () => {
  const к = mkdtempSync(`${tmpdir()}/sc-`);
  mkdirSync(`${к}/s`);
  writeFileSync(`${к}/s/index.html`, '<a href="https://github.com/Scatik146/kal">GitHub</a>');
  writeFileSync(`${к}/s/NOTICE`, 'https://github.com/Scatik146\n');
  assert.deepEqual(собрать(`${к}/s`, `${к}/sc`), { вSC: [], вGH: [] });
  assert.equal(readFileSync(`${к}/sc/NOTICE`, 'utf8'), 'https://sourcecraft.dev/scatik146\n');
  assert.match(readFileSync(`${к}/sc/index.html`, 'utf8'), /sourcecraft\.dev\/scatik146\/kal/);
  writeFileSync(`${к}/s/b.html`, 'https://sourcecraft.dev/x');
  assert.equal(собрать(`${к}/s`, `${к}/sc`).вGH.length, 1);
});
