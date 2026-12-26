#!/bin/bash
# Живая проба замка на отправку: временные репозитории вместо GitHub, настоящие не трогает.
# Запуск из корня ii-komanda: bash tools/otpravit-zhivaya-proba.sh
python3 -I tools/otpravit_proverka.py | tail -1
python3 -I tools/otpravit_proverka.py --pokazat
