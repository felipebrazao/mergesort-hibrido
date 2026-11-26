$ErrorActionPreference='Stop'
$raiz=Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $raiz
$jdk=Get-ChildItem -LiteralPath "$raiz\.ferramentas" -Directory -Filter 'jdk-21*' | Select-Object -First 1
$java=Join-Path $jdk.FullName 'bin\java.exe'
# Extensão predefinida: 655360 = 5*2^17 gera folhas de 20/40 elementos.
foreach($b in @(@('quase','ajuste'),@('decrescente','avaliacao'),@('aleatorio','ajuste'),@('crescente','avaliacao'),@('decrescente','ajuste'),@('aleatorio','avaliacao'),@('crescente','ajuste'),@('quase','avaliacao'))) {
 $nome="$($b[0])-$($b[1])-655360"
 $perfil=$b[0];$fase=$b[1]
 & $java -jar target\benchmarks.jar final $perfil $fase 655360 *> "resultados\final\$nome.log"
 if($LASTEXITCODE -ne 0){throw "Falha no complemento $nome"}
 "$(Get-Date -Format o) COMPLEMENTO $nome" | Add-Content -Encoding UTF8 resultados\final\progresso.log
}
