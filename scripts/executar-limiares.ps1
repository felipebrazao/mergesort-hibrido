$ErrorActionPreference='Stop'
$raiz=Split-Path $PSScriptRoot -Parent
Set-Location -LiteralPath $raiz
$destino=Join-Path $raiz 'resultados\complementar-limiares'
New-Item -ItemType Directory -Force $destino | Out-Null
$utf8=[Text.UTF8Encoding]::new($false)
Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public static class EnergiaLimiares { [StructLayout(LayoutKind.Sequential)] public struct STATUS { public byte ACLineStatus, BatteryFlag, BatteryLifePercent, SystemStatusFlag; public uint BatteryLifeTime, BatteryFullLifeTime; } [DllImport("kernel32.dll")] public static extern bool GetSystemPowerStatus(out STATUS status); [DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint flags); }'
function Exigir-Ambiente {
 $e=New-Object EnergiaLimiares+STATUS
 [void][EnergiaLimiares]::GetSystemPowerStatus([ref]$e)
 if($e.ACLineStatus -ne 1){throw 'Alimentação externa ausente. Conectar à tomada e retomar.'}
 if((powercfg /getactivescheme | Out-String) -notmatch '381b4222-f694-41f0-9685-ff5bb260df2e'){throw 'O modo de energia deve ser Equilibrado.'}
}
function Executar-Nativo([string]$exe,[string[]]$argumentos,[string]$log) {
 $anterior=$ErrorActionPreference
 try {$ErrorActionPreference='Continue'; & $exe @argumentos *> $log; $codigo=$LASTEXITCODE}
 finally {$ErrorActionPreference=$anterior}
 if($codigo -ne 0){throw "Falha nativa $codigo; consultar $log"}
}
function Completo([string]$arquivo) {
 if(-not(Test-Path -LiteralPath $arquivo)){return $false}
 try {
  $dados=Get-Content -LiteralPath $arquivo -Raw | ConvertFrom-Json
  if($dados.Count -ne 6){return $false}
  $vs=@($dados | ForEach-Object {$_.params.variante} | Sort-Object)
  if(($vs -join ',') -ne 'H128,H256,H32,H512,H64,PURO'){return $false}
  foreach($d in $dados){if($d.primaryMetric.rawData.Count -ne 3){return $false};foreach($f in $d.primaryMetric.rawData){if($f.Count -ne 10){return $false}}}
  return $true
 } catch {return $false}
}
Exigir-Ambiente
$preservacao=Join-Path $destino 'preservacao-principal.json'
if(-not(Test-Path -LiteralPath $preservacao)){
 $manifesto=@{}
 foreach($pasta in @('final','analise')){
  Get-ChildItem -LiteralPath (Join-Path $raiz "resultados\$pasta") -Recurse -File | ForEach-Object {
   $nomeRelativo=$_.FullName.Substring($raiz.Length+1).Replace('\','/')
   $manifesto[$nomeRelativo]=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  }
 }
 [IO.File]::WriteAllText($preservacao,($manifesto | ConvertTo-Json),$utf8)
}
$jdk=Get-ChildItem -LiteralPath "$raiz\.ferramentas" -Directory -Filter 'jdk-21*' | Select-Object -First 1
$java=Join-Path $jdk.FullName 'bin\java.exe'
$jshell=Join-Path $jdk.FullName 'bin\jshell.exe'
$hash=(Get-FileHash -LiteralPath target\benchmarks.jar -Algorithm SHA256).Hash
$commit=(git -c safe.directory=C:/artigo-isaac rev-parse HEAD).Trim()
$ambiente=Join-Path $destino 'ambiente.json'
if(Test-Path -LiteralPath $ambiente){
 $previo=Get-Content -LiteralPath $ambiente -Raw | ConvertFrom-Json
 if($previo.jar_sha256 -ne $hash -or $previo.revisao_codigo -ne $commit){throw 'JAR ou commit mudou durante a campanha; não misturar execuções.'}
} else {
 $os=Get-CimInstance Win32_OperatingSystem; $cpu=Get-CimInstance Win32_Processor
 $proc=New-Object System.Diagnostics.Process
 $proc.StartInfo=New-Object System.Diagnostics.ProcessStartInfo
 $proc.StartInfo.FileName=$java;$proc.StartInfo.Arguments='--version';$proc.StartInfo.UseShellExecute=$false;$proc.StartInfo.RedirectStandardOutput=$true;$proc.StartInfo.CreateNoWindow=$true
 [void]$proc.Start();$versao=$proc.StandardOutput.ReadToEnd();$proc.WaitForExit()
 $info=[ordered]@{data=(Get-Date -Format o);java=$versao.Trim();processador=$cpu.Name.Trim();ram_utilizavel_bytes=(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory;sistema=$os.Caption;build=$os.BuildNumber;energia=(powercfg /getactivescheme | Out-String).Trim();alimentacao_externa=$true;jar_sha256=$hash;revisao_codigo=$commit;jmh='1.37';forks=3;aquecimentos=5;medidas=10;duracao_ms=200;threads=1;heap='-Xms1g -Xmx1g';gc='G1';semente_ordem=27112026;variantes=@('PURO','H32','H64','H128','H256','H512')}
 [IO.File]::WriteAllText($ambiente,($info | ConvertTo-Json -Depth 5),$utf8)
 $fontes=@(Get-ChildItem src -Recurse -Filter '*.java' | ForEach-Object {[ordered]@{arquivo=$_.FullName.Substring($raiz.Length+1).Replace('\','/');sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash}})
 [IO.File]::WriteAllText((Join-Path $destino 'codigo-medido.json'),($fontes | ConvertTo-Json -Depth 4),$utf8)
}
$blocos=New-Object 'System.Collections.Generic.List[object]'
foreach($perfil in @('aleatorio','crescente','decrescente','quase')){foreach($fase in @('ajuste','avaliacao')){foreach($n in @(1024,4096,16384,65536,262144,655360,1048576)){$blocos.Add([ordered]@{perfil=$perfil;fase=$fase;n=$n})}}}
$rng=New-Object Random 27112026
for($i=$blocos.Count-1;$i -gt 0;$i--){$j=$rng.Next($i+1);$temp=$blocos[$i];$blocos[$i]=$blocos[$j];$blocos[$j]=$temp}
$ordem=Join-Path $destino 'ordem-blocos.json'
if(-not(Test-Path -LiteralPath $ordem)){[IO.File]::WriteAllText($ordem,($blocos | ConvertTo-Json -Depth 4),$utf8)}
try {
 [void][EnergiaLimiares]::SetThreadExecutionState([uint32]2147483649)
 $indice=0
 foreach($b in $blocos){
  $indice++;Exigir-Ambiente
  if((Get-FileHash -LiteralPath target\benchmarks.jar -Algorithm SHA256).Hash -ne $hash){throw 'JAR alterado.'}
  $nome="$($b.perfil)-$($b.fase)-$($b.n)"
  $json=Join-Path $destino "$nome.json"; $log=Join-Path $destino "$nome.log"
  if(Completo $json){Write-Output "[$indice/56] Retomada: $nome";continue}
  if(Test-Path -LiteralPath $json){throw "Bloco incompleto preservado: $json. Arquivar antes de retomar."}
  Write-Output "[$indice/56] Medindo: $nome"
  Executar-Nativo $java @('-jar','target\benchmarks.jar','complementar-limiares',$b.perfil,$b.fase,[string]$b.n) $log
  Exigir-Ambiente
  if(-not(Completo $json)){throw "Bloco inválido: $nome"}
  [IO.File]::AppendAllText((Join-Path $destino 'progresso.log'),"$(Get-Date -Format o) CONCLUÍDO $indice/56 $nome`n",$utf8)
 }
 $contagens=Join-Path $destino 'contagens.csv'
 if(-not(Test-Path -LiteralPath $contagens)){
  Write-Output 'Executando contagens separadas das medições de tempo.'
  Executar-Nativo $jshell @('-R-Dsaida=resultados/complementar-limiares','-R-Dvariantes=PURO,H32,H64,H128,H256,H512','--class-path','target\benchmarks.jar','scripts\contagens.jsh') (Join-Path $destino 'contagens.log')
 }
 [IO.File]::AppendAllText((Join-Path $destino 'progresso.log'),"$(Get-Date -Format o) COLETA E CONTAGENS CONCLUÍDAS`n",$utf8)
} finally {[void][EnergiaLimiares]::SetThreadExecutionState([uint32]2147483648)}
