# install.ps1 — instala o skill em ~/.config/opencode/skills/estatistica-testes-interpretacao
# Grava em UTF-8 sem BOM e verifica os primeiros bytes.

$ErrorActionPreference = "Stop"

$dir  = Join-Path $HOME ".config\opencode\skills\estatistica-testes-interpretacao"
$path = Join-Path $dir "SKILL.md"

if (-not (Test-Path (Join-Path $PSScriptRoot "SKILL.md"))) {
    Write-Error "SKILL.md não encontrado em $PSScriptRoot"
    exit 1
}

New-Item -ItemType Directory -Force -Path $dir | Out-Null

$content = Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot "SKILL.md")
[System.IO.File]::WriteAllText($path, $content, [System.Text.UTF8Encoding]::new($false))

$b = [System.IO.File]::ReadAllBytes($path)
$hasBom = ($b.Length -ge 3 -and $b[0] -eq 0xEF -and $b[1] -eq 0xBB -and $b[2] -eq 0xBF)
$head = ($b[0..([Math]::Min(15, $b.Length - 1))] | ForEach-Object { $_.ToString("X2") }) -join " "

Write-Output "Instalado: $path"
Write-Output "Tamanho: $($b.Length) bytes | Tem BOM: $hasBom | Hex: $head"