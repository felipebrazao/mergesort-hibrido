$ErrorActionPreference='Stop'
$raiz=Split-Path $PSScriptRoot -Parent
$tools=Join-Path $raiz '.ferramentas'
New-Item -ItemType Directory -Force -Path $tools | Out-Null
$arquivo=Join-Path $tools 'jdk21.zip'
$url='https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.13.1%2B2/OpenJDK21U-jdk_x64_windows_hotspot_21.0.13.1_2.zip'
$sha='bbebea1469996b276683c9299c227b294f85c847039c82633218186a4ad4fbf2'
if(-not(Test-Path -LiteralPath "$tools\jdk-21.0.13.1+2\bin\java.exe")) {
 & curl.exe -L --fail --silent --show-error -o $arquivo $url
 if($LASTEXITCODE -ne 0){throw 'Falha no download do Java'}
 if((Get-FileHash -LiteralPath $arquivo -Algorithm SHA256).Hash.ToLower() -ne $sha){throw 'Checksum do Java divergente'}
 Expand-Archive -LiteralPath $arquivo -DestinationPath $tools -Force
}
$env:JAVA_HOME=Join-Path $tools 'jdk-21.0.13.1+2'
$env:Path="$env:JAVA_HOME\bin;$env:Path"
& "$env:JAVA_HOME\bin\java.exe" --version
Write-Output 'Java 21 configurado somente nesta sessão PowerShell.'
