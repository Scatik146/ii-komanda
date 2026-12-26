% Запуск: python3 -I kolybel/iskat.py --proverit <drakon-graf>/site/experiments/prolog/lib
:- use_module(library(plunit)).
:- ensure_loaded('derevo.pl').
:- ensure_loaded('resheniya.pl').
:- ensure_loaded('kuda.pl').
:- begin_tests(kuda).
% 1. У каждой полки есть место, у каждого слова - полка
test(полка_без_места, fail) :- полка(П, _), \+ где(П, _, _, _).
test(слово_без_полки, fail) :- слово(_, П), \+ полка(П, _).
test(узла_нет_в_дереве, fail) :- узел_полка(У, _), \+ узел(У, _, _).
% 2
test(мир_книги_в_своей_ветке, nondet) :- куда('джинн', мир_книги, 'komi-perm-game-calendar', 'mir-knigi', _).
% 3
test(мира_книги_нет_в_main, fail) :- где(мир_книги, 'komi-perm-game-calendar', main, _).
% 4. Ребёнок берёт полку родителя
test(наследует, nondet) :- полка_узла(xeon, команда).
% 5. Своя полка сильнее родительской
test(своя_сильнее, fail) :- полка_узла(mir_knigi, календарь).
% 6
test(слово, nondet) :- полка_слова('октава', календарь).
% 7
test(чужое_слово, fail) :- полка_слова('октава', уроки).
% 8. Название из дерева, второй раз не записано
test(из_дерева, nondet) :- полка_слова('Сервер SCATIKWORK', команда).
% 9. Тема из resheniya.pl
test(из_решений, nondet) :- полка_слова('пять цифр', решения).
:- end_tests(kuda).
