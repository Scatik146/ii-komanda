# Сервер команды (Windows): опись — что установлено, что стартует само, что ест память.
# Только читает: ничего не ставит, не удаляет и не выключает. Права администратора не нужны.
# Запуск в PowerShell одной строкой:
#   irm https://raw.githubusercontent.com/Scatik146/ii-komanda/main/tools/server-opis-windows.ps1 | iex
# Печатает только имена, версии и размеры: без путей, адресов и ключей. Итог — в komanda/SERVER.md (переносит Марьям).

function Razdel($imya) { ""; "--- $imya ---" }

function Programmy {            # из реестра; Win32_Product не брать: он запускает проверку установщиков
  $vetki = 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*',
           'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*',
           'HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*'
  Get-ItemProperty $vetki -ErrorAction SilentlyContinue |
    Where-Object { $_.DisplayName -and -not $_.SystemComponent } |
    Sort-Object DisplayName -Unique |
    ForEach-Object { "{0} | {1} | {2} МБ" -f $_.DisplayName, $_.DisplayVersion, [int]($_.EstimatedSize / 1024) }
}

function Iz-Magazina {          # из Microsoft Store и поставленные своим пакетом (Claude); без системных
  Get-AppxPackage -ErrorAction SilentlyContinue |
    Where-Object { -not $_.IsFramework -and $_.SignatureKind -in 'Store', 'Developer' } |
    Sort-Object Name | ForEach-Object { "{0} | {1}" -f $_.Name, $_.Version }
}

function Avtozapusk {           # только имена: в командах бывают пути с именем пользователя
  Get-CimInstance Win32_StartupCommand | Sort-Object Name -Unique | ForEach-Object { $_.Name }
}

function Zadaniya {             # задания планировщика, кроме системных
  Get-ScheduledTask | Where-Object { $_.TaskPath -notlike '\Microsoft\*' } |
    ForEach-Object { "{0} | {1}" -f $_.TaskName, $_.State }
}

function Pamyat {               # 15 самых тяжёлых программ, одинаковые процессы сложены
  Get-Process | Group-Object ProcessName |
    ForEach-Object { [pscustomobject]@{ Imya = $_.Name; MB = [int](($_.Group | Measure-Object WorkingSet64 -Sum).Sum / 1MB); Shtuk = $_.Count } } |
    Sort-Object MB -Descending | Select-Object -First 15 |
    ForEach-Object { "{0} | {1} МБ | процессов {2}" -f $_.Imya, $_.MB, $_.Shtuk }
}

function Itogo {
  $o = Get-CimInstance Win32_OperatingSystem
  "Свободно памяти: {0} из {1} МБ" -f [int]($o.FreePhysicalMemory / 1024), [int]($o.TotalVisibleMemorySize / 1024)
  Get-PSDrive -PSProvider FileSystem | Where-Object Used | ForEach-Object { "Диск {0}: свободно {1} ГБ" -f $_.Name, [int]($_.Free / 1GB) }
}

"=== Для Марьям (опись Windows) $(Get-Date -Format 'dd.MM.yyyy HH:mm') ==="
Razdel 'программы';          Programmy
Razdel 'из магазина';        Iz-Magazina
Razdel 'автозапуск';         Avtozapusk
Razdel 'задания';            Zadaniya
Razdel 'память, первые 15';  Pamyat
Razdel 'итого';              Itogo
"=== конец ==="
