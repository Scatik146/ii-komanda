#!/usr/bin/env bash
# Сервер команды SCATIKWORK (WSL Ubuntu): сводка конфигурации — программы и железо.
# Только читает: ничего не ставит, sudo не нужен. Без IP, паролей и ключей.
# Запуск в окне Ubuntu одной строкой:
#   curl -fsSL https://raw.githubusercontent.com/Scatik146/ii-komanda/main/tools/server-svodka.sh | bash
# Итог — в komanda/SERVER.md (переносит Марьям). Брифинг 05.12 23:43, § 4.

export LC_ALL=C.UTF-8           # lscpu и free печатают по-английски и в русской системе

stroka() { printf '%-16s %s\n' "$1" "$2"; }

versiya() {                      # имя команда → первая строка версии или «НЕТ»
  if command -v "$2" >/dev/null 2>&1; then
    stroka "$1" "$("$2" --version 2>&1 | head -1)"
  else
    stroka "$1" "НЕТ"
  fi
}

windows() {                      # команда PowerShell на стороне Windows → вывод
  powershell.exe -NoProfile -Command "$1" 2>/dev/null | tr -d '\r' | sed '/^$/d'
}

programmy() {
  echo "--- программы (WSL) ---"
  stroka "Ubuntu" "$(. /etc/os-release; echo "$PRETTY_NAME")"
  stroka "WSL ядро" "$(uname -r)"
  versiya "gforth" gforth
  versiya "SWI-Prolog" swipl
  versiya "Python" python3
  versiya "pip" pip3
  versiya "git" git
  versiya "gh" gh
  versiya "node" node
  versiya "npm" npm
  versiya "claude" claude
  versiya "src" src
  versiya "ollama" ollama
  versiya "llama-cli" llama-cli
  versiya "docker" docker
  stroka "torch" "$(python3 -c 'import torch; print(torch.__version__, "cuda:", torch.cuda.is_available())' 2>/dev/null || echo НЕТ)"
}

zhelezo-wsl() {
  echo "--- железо, как видит WSL ---"
  stroka "процессор" "$(lscpu | sed -n 's/^Model name:[[:space:]]*//p' | head -1)"
  stroka "ядер/потоков" "$(nproc)"
  stroka "AVX2/AVX512" "$(grep -o -w 'avx2\|avx512f' /proc/cpuinfo | sort -u | tr '\n' ' ')"
  stroka "память WSL" "$(free -h | awk '/^Mem:/{print $2 " всего, " $7 " свободно"}')"
  stroka "диск /" "$(df -h / | awk 'NR==2{print $2 " всего, " $4 " свободно"}')"
  stroka "nvidia-smi" "$(nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader 2>/dev/null || echo НЕТ)"
}

zhelezo-windows() {
  echo "--- железо, как видит Windows ---"
  command -v powershell.exe >/dev/null 2>&1 || { echo "НЕТ (powershell.exe не виден из WSL)"; return; }
  windows "(Get-CimInstance Win32_OperatingSystem | % { \$_.Caption + ' ' + \$_.Version })"
  windows "Get-CimInstance Win32_Processor | % { 'CPU: ' + \$_.Name + ', ядер ' + \$_.NumberOfCores + ', потоков ' + \$_.NumberOfLogicalProcessors }"
  windows "'ОЗУ: ' + [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB,1) + ' ГБ'"
  windows "Get-CimInstance Win32_VideoController | % { 'GPU: ' + \$_.Name + ', драйвер ' + \$_.DriverVersion }"
  windows "Get-CimInstance Win32_LogicalDisk -Filter 'DriveType=3' | % { 'Диск ' + \$_.DeviceID + ' ' + [math]::Round(\$_.Size/1GB) + ' ГБ, свободно ' + [math]::Round(\$_.FreeSpace/1GB) + ' ГБ' }"
  windows "Get-CimInstance Win32_DiskDrive | % { 'Накопитель: ' + \$_.Model + ', ' + [math]::Round(\$_.Size/1GB) + ' ГБ' }"
}

svodka() {
  echo "=== Для Марьям: сводка $(uname -n) ($(date '+%d.%m.%Y %H:%M')) ==="
  programmy
  zhelezo-wsl
  zhelezo-windows
  echo "=== конец: скопируйте всё между строками === в чат Марьям ==="
}

svodka
