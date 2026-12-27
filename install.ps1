# install.ps1 — instala o skill em ~/.config/opencode/skills/estatistica-testes-interpretacao
# Cria backup com timestamp, copia SKILL.md e references/, grava em UTF-8 sem BOM e verifica os primeiros bytes.

$ErrorActionPreference = "Stop"

$src     = Join-Path $PSScriptRoot "SKILL.md"
$srcRefs = Join-Path $PSScriptRoot "references"
$dir     = Join-Path $HOME ".config\opencode\skills\estatistica-testes-interpretacao"
$path    = Join-Path $dir "SKILL.md"
$refDir  = Join-Path $dir "references"

if (-not (Test-Path $src)) {
    Write-Error "SKILL.md não encontrado em $PSScriptRoot"
    exit 1
}

New-Item -ItemType Directory -Force -Path $dir | Out-Null

$stamp = Get-Date -Format "yyyyMMdd-HHmmss"

if (Test-Path $path) {
    Copy-Item $path "$path.$stamp.bak" -Force
    Write-Output "Backup criado: $path.$stamp.bak"
}

$content = Get-Content -Raw -Encoding UTF8 $src
[System.IO.File]::WriteAllText($path, $content, [System.Text.UTF8Encoding]::new($false))

if (Test-Path $srcRefs) {
    if (Test-Path $refDir) {
        Copy-Item $refDir "$refDir.$stamp.bak" -Recurse -Force
        Remove-Item $refDir -Recurse -Force
    }
    Copy-Item $srcRefs $refDir -Recurse -Force
    $nRefs = (Get-ChildItem $refDir -Recurse -File).Count
    Write-Output "Referências instaladas: $nRefs ficheiros"
}

$b = [System.IO.File]::ReadAllBytes($path)
$hasBom = ($b.Length -ge 3 -and $b[0] -eq 0xEF -and $b[1] -eq 0xBB -and $b[2] -eq 0xBF)
$head = ($b[0..([Math]::Min(15, $b.Length - 1))] | ForEach-Object { $_.ToString("X2") }) -join " "

if ($hasBom) {
    Write-Error "BOM detetado em $path"
    exit 1
}

Write-Output "Instalado: $path"
Write-Output "Tamanho: $($b.Length) bytes | Tem BOM: $hasBom | Hex: $head"
