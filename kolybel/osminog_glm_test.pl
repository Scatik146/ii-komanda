% Запуск из корня ii-komanda: swipl -g run_tests -t halt kolybel/osminog_glm_test.pl
:- use_module(library(plunit)).
:- ensure_loaded('osminog_glm.pl').
:- ensure_loaded('uroki.pl').
:- begin_tests(osminog_glm).
% 1
test(лимит_ждём, all(Д == [ждать_сброса])) :- что_делать(1308, Д).
% 2
test(подписка_к_учителю, all(Д == [спросить_учителя])) :- что_делать(1309, Д).
% 3
test(незнакомый_код, all(Д == [повторить_до_трёх_раз])) :- что_делать(500, Д).
% 4
test(лимит_не_повторяем_сразу, fail) :- что_делать(1308, повторить_до_трёх_раз).
% 5
test(время, all(М == [21, 22])) :- member(П, [2, 3]), по_москве(П, М).
% 6
test(всё_можно_в_песочнице) :- режим_разрешён(yolo, песочница).
% 7
test(всё_нельзя_без_ограды, fail) :- режим_разрешён(yolo, без_ограды).
% 8
test(проверенное_наружу, nondet) :- можно_отдать(проверено).
% 9
test(ноль_не_проходит, fail) :- можно_отдать(не_проверено).
% 10
test(правило_урока, nondet) :- правило(код_ноль, П), atom(П).
% 11
test(нет_такого_урока, fail) :- правило(нет_такого, _).
% 12
test(уроки_дня) :- уроки_дня('2026-12-21', [старая_запись]).
% 13
test(программа_найдена, nondet) :- подтверждено(программа).
% 14
test(чего_не_пробовали_не_подтверждено, fail) :- подтверждено(связка_ключей).
% 15
test(лечим_список_моделей, all(Ч == ['ZCODE_BUILTIN_PROVIDER_CONFIG_FILE'])) :-
    лечение('无法定位 CLI ZCode Built-in Provider Config：/opt/ZCode', _, Ч).
% 16
test(незнакомая_беда, fail) :- лечение('socket hang up', _, _).
% 17
test(лечим_вход, all(Ч == ['server-glm-ochered.sh --vhod'])) :-
    лечение('Error: Select a model before sending a message', _, Ч).
:- end_tests(osminog_glm).
