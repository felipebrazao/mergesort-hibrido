$ErrorActionPreference='Stop'
$raiz=Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $raiz
$progresso=Join-Path $raiz 'resultados\final\progresso.log'
if(Test-Path -LiteralPath $progresso){$texto=[IO.File]::ReadAllText($progresso);[IO.File]::WriteAllText($progresso,$texto,[Text.UTF8Encoding]::new($false))}
$jdk=Get-ChildItem -LiteralPath "$raiz\.ferramentas" -Directory -Filter 'jdk-21*' | Select-Object -First 1
$java=Join-Path $jdk.FullName 'bin\java.exe'
New-Item -ItemType Directory -Force resultados\preparacao | Out-Null
foreach($b in @(@('crescente','ajuste','1048576'),@('aleatorio','avaliacao','262144'))) {
 $nome="$($b[0])-$($b[1])-$($b[2])"
 foreach($ext in @('json','log')) {Copy-Item -LiteralPath "resultados\final\$nome.$ext" -Destination "resultados\preparacao\$nome.$ext" -ErrorAction Stop}
 $perfil=$b[0];$fase=$b[1];$n=$b[2]
 & $java -jar target\benchmarks.jar final $perfil $fase $n *> "resultados\final\$nome.log"
 if($LASTEXITCODE -ne 0){throw "Falha na repetição $nome"}
 "$(Get-Date -Format o) REPETIDO $nome por instalação concorrente inicial" | Add-Content -Encoding UTF8 resultados\final\progresso.log
}
