$ErrorActionPreference='Stop'
$raiz=Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $raiz
$jdk=Get-ChildItem -LiteralPath "$raiz\.ferramentas" -Directory -Filter 'jdk-21*' | Select-Object -First 1
$java=if($jdk){Join-Path $jdk.FullName 'bin\java.exe'}else{'java'}
$proc=New-Object System.Diagnostics.Process
$proc.StartInfo=New-Object System.Diagnostics.ProcessStartInfo
$proc.StartInfo.FileName=$java;$proc.StartInfo.Arguments='-version';$proc.StartInfo.UseShellExecute=$false;$proc.StartInfo.RedirectStandardError=$true;$proc.StartInfo.CreateNoWindow=$true
[void]$proc.Start();$versao=$proc.StandardError.ReadToEnd();$proc.WaitForExit()
$os=Get-CimInstance Win32_OperatingSystem
$cpu=Get-CimInstance Win32_Processor
$info=[ordered]@{data=(Get-Date -Format o);java=$versao.Trim();processador=$cpu.Name.Trim();nucleos=$cpu.NumberOfCores;processadores_logicos=$cpu.NumberOfLogicalProcessors;ram_utilizavel_bytes=(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory;sistema=$os.Caption;build=$os.BuildNumber;energia=(powercfg /getactivescheme | Out-String).Trim();bateria=(Get-CimInstance Win32_Battery | Select-Object BatteryStatus,EstimatedChargeRemaining);jar_sha256=(Get-FileHash target\benchmarks.jar -Algorithm SHA256).Hash;revisao_codigo=(git -c safe.directory=C:/artigo-isaac rev-parse HEAD);jmh='1.37'}
New-Item -ItemType Directory -Force resultados\final | Out-Null
$info | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 resultados\final\ambiente-atual.json
