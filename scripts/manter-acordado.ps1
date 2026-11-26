$ErrorActionPreference='Stop'
Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public static class VigiliaExperimento { [DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint flags); }'
try {
 [void][VigiliaExperimento]::SetThreadExecutionState([uint32]2147483649)
 $root=Split-Path $PSScriptRoot -Parent
 while((Get-ChildItem -LiteralPath "$root\resultados\final" -Filter '*.json' | Where-Object {$_.Name -match '^(aleatorio|crescente|decrescente|quase)-'}).Count -lt 48) {Start-Sleep -Seconds 15}
} finally { [void][VigiliaExperimento]::SetThreadExecutionState([uint32]2147483648) }
