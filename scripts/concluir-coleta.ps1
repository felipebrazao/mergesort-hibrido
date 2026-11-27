$ErrorActionPreference='Stop'
$raiz=Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $raiz
Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public static class VigiliaFinal { [DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint flags); }'
try {
 [void][VigiliaFinal]::SetThreadExecutionState([uint32]2147483649)
 do {
  $completos=@(Get-ChildItem -LiteralPath resultados\final -Filter '*.json' | Where-Object {$_.Name -match '^(aleatorio|crescente|decrescente|quase)-' -and $_.Length -gt 100})
  if($completos.Count -lt 48){Start-Sleep -Seconds 15}
 } while($completos.Count -lt 48)
 foreach($f in $completos) {$dados=Get-Content -LiteralPath $f.FullName -Raw -Encoding UTF8 | ConvertFrom-Json;if($dados.Count -ne 9){throw "Bloco incompleto: $($f.Name)"}}
 & powershell -NoProfile -ExecutionPolicy Bypass -File scripts\repetir-preparacao.ps1
 if($LASTEXITCODE -ne 0){throw 'Falha ao repetir blocos iniciais'}
 & powershell -NoProfile -ExecutionPolicy Bypass -File scripts\complementar.ps1
 if($LASTEXITCODE -ne 0){throw 'Falha no tamanho complementar'}
 $jdk=Get-ChildItem -LiteralPath "$raiz\.ferramentas" -Directory -Filter 'jdk-21*' | Select-Object -First 1
 $preferencia=$ErrorActionPreference
 try {
  $ErrorActionPreference='Continue'
  & (Join-Path $jdk.FullName 'bin\jshell.exe') --class-path target\benchmarks.jar scripts\contagens.jsh *> resultados\final\contagens.log
  $codigo=$LASTEXITCODE
 } finally {$ErrorActionPreference=$preferencia}
 if($codigo -ne 0){throw 'Falha na contagem'}
 "$(Get-Date -Format o) COLETA E CONTAGENS CONCLUÍDAS" | Add-Content -Encoding UTF8 resultados\final\progresso.log
} finally { [void][VigiliaFinal]::SetThreadExecutionState([uint32]2147483648) }
