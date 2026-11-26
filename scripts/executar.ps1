param([ValidateSet('piloto','final','contagens')][string]$Modo='piloto')
$ErrorActionPreference='Stop'
$raiz=Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $raiz
$jdk=Get-ChildItem -LiteralPath "$raiz\.ferramentas" -Directory -Filter 'jdk-21*' | Select-Object -First 1
if ($jdk) { $java=Join-Path $jdk.FullName 'bin\java.exe' } else { $java='java' }
if($Modo -ne 'final') { & $java -jar target\benchmarks.jar $Modo; if($LASTEXITCODE -ne 0){throw 'Execução falhou'}; exit }
New-Item -ItemType Directory -Force resultados\final | Out-Null
$blocos=@()
foreach($perfil in @('aleatorio','crescente','decrescente','quase')) {
 foreach($fase in @('ajuste','avaliacao')) {
  foreach($n in @(1024,4096,16384,65536,262144,1048576)) { $blocos+=,@($perfil,$fase,$n) }
 }
}
$rng=[System.Random]::new(27112026)
for($i=$blocos.Count-1;$i -gt 0;$i--) { $j=$rng.Next($i+1);$tmp=$blocos[$i];$blocos[$i]=$blocos[$j];$blocos[$j]=$tmp }
$blocos | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 resultados\final\ordem-blocos.json
$index=0
foreach($bloco in $blocos) {
 $index++;$perfil=$bloco[0];$fase=$bloco[1];$n=$bloco[2]
 $nome="$perfil-$fase-$n"
 if(Test-Path -LiteralPath "resultados\final\$nome.json") { continue }
 "$(Get-Date -Format o) BLOCO $index/$($blocos.Count) $nome" | Tee-Object -FilePath resultados\final\progresso.log -Append
 & $java -jar target\benchmarks.jar final $perfil $fase $n *> "resultados\final\$nome.log"
 if($LASTEXITCODE -ne 0) {throw "Falha no bloco $nome; consultar log"}
}
